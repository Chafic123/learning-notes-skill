# lessons: Publish wipes images, and paginating a feed

2026-12-03 · A WhatsApp AI assistant SaaS (React frontend, Spring Boot DB service, NestJS WhatsApp/AI service, API gateway, Docker Compose locally)

**What we did:** Fixed a bug where publishing an announcement deleted its images, then added server-side pagination to the "What's New" feed.

## 1. Lessons

### Lesson 1: A PUT that sends half the object deletes the rest
**What happened:** In the admin Announcements list, clicking Publish removed all images of the announcement (seen on staging and production). The developer asked the AI to find the root cause before fixing. It traced the frontend handler `handleQuickPublishToggle`, which sent only `{content, publishedAt}`. The backend `update()` is a full replace, and `applyMedia` sets media to null when `mediaUrls` is absent.
**Root cause / concept:** PUT is a full replace, not a patch. A missing field means "set to empty", not "leave alone". The industry alternative is PATCH (partial update) or a dedicated endpoint such as `POST /publish`.
> **Rule:** If an endpoint is a full replace, always send the full object. Never send a partial payload to a PUT.
**How we worked with the AI:** The developer asked for root cause first, not a fix. The AI named the exact handler and method. Line numbers and the real backend file path: to check.

### Lesson 2: A test can be the spec. Read it before changing the backend
**What happened:** The AI first planned to change the backend too. It then found an existing test, `anUpdateWithNoMediaUrlDetachesTheExistingOne`, written by a teammate, which pins the "no mediaUrls means detach" behaviour on purpose. It dropped the backend change and made a frontend-only fix: send the current `mediaUrls`.
**Root cause / concept:** A test that names a behaviour documents a decision. Changing it breaks the contract other clients may rely on (contract testing, backward compatibility). Fix the caller that broke the contract, not the contract.
> **Rule:** Before changing shared behaviour, search for a test that pins it. If one exists, the behaviour is intended until the owner says otherwise.
**How we worked with the AI:** The AI changed its own plan after finding evidence. That is the habit to want: plan, check against the code, then revise. The wrong first plan is part of the lesson.

### Lesson 3: No test runner? Reproduce it live, both ways
**What happened:** The frontend has no test runner. The AI proved the fix on the local stack. Fix removed: publish gave 0 images. Fix restored: 2 images, order kept. Unpublish: still 2.
**Root cause / concept:** Verification does not need a framework. Show the failure, show the fix, show a neighbouring case (unpublish, order). This is "red, green, regression check" done by hand. The longer-term fix is adding a frontend test runner (Vitest is the common choice with Vite; to check what the team prefers).
> **Rule:** Never claim a fix without watching the bug fail first, then pass.
**How we worked with the AI:** The developer accepted a live reproduction as evidence in place of tests. Ask for the "before" result, not only the "after".

### Lesson 4: Pagination needs a separate count, and clamped inputs
**What happened:** The "What's New" feed got `page` and `size` (default 10, max 50, clamped), plus `total` and `hasMore`. The unread count became its own COUNT query, so the bell badge stays right even when the client asks for 1 item. Four new JUnit tests were written first and seen failing. Full suite: 789/789.
**Root cause / concept:** Page data and summary data are different questions. If the badge is computed from the returned page, it changes with `size`. Clamping `size` protects the DB from `size=1000000` (a cheap denial of service). Offset pagination is simple; the alternative, cursor (keyset) pagination, is steadier on large or fast-changing lists.
> **Rule:** Compute totals and counts independently of the page being returned. Always cap page size on the server.
**How we worked with the AI:** Tests first (TDD) and watched failing, so the tests prove they can fail. Which file or class holds the new COUNT query: to check.

### Lesson 5: Extract a shared component when the second page needs it
**What happened:** The developer asked to change "Load more" to numbered pages, matching other pages. A shared `ListPager` component was extracted.
**Root cause / concept:** Consistency is a UX requirement, and a shared component is how you keep it. Extract on the second use, not before (rule of three is a softer version). Trade-off: a shared component couples pages, so its props must stay small.
> **Rule:** If a pattern exists on other pages, reuse or extract it. Do not build a new variant.
**How we worked with the AI:** The developer redirected the design mid-task. Which other pages use the pager and what its props are: to check.

## 2. Stack & debugging
Only the parts touched.

| Component | Technology | Job | Run locally |
|---|---|---|---|
| Frontend | React + Vite | Admin UI (Announcements, What's New) | to check (likely `npm run dev`) |
| DB service | Spring Boot, Postgres, Flyway | Announcements API, pagination, migrations | to check (Docker Compose) |
| WhatsApp/AI service | NestJS | WhatsApp and AI | Not touched this time |
| Gateway | API gateway | Routes requests | Not touched this time |

```
Browser (React) -> API gateway -> db-service (Spring Boot) -> Postgres
```

- Backend tests: run the full suite (789 passed) or a single JUnit test by name. Exact command: to check (Maven or Gradle).
- Frontend: no test runner. Verify live on the local stack.
- Logs, direct API calls, read-only DB inspection: to check.
- Migrations: Flyway is in use. No migration was mentioned for this work (to check if pagination needed one).

## 3. AI engineering
Nothing new this time as a product feature. AI angle: the AI helped build the work, not as an LLM feature. A feed for a WhatsApp AI product would later matter for AI work: paginated, capped reads are what you want before feeding lists into a prompt, because context windows and tokens are limited. Prompt payloads should never include secrets such as internal tokens found in config.

## 4. Architecture & system design
- Where it sits: frontend caller bug plus a backend list endpoint in the DB service.
- **Idempotent, full-replace PUT:** the publish bug. Sending the same full object twice gives the same result; sending a partial one destroys data.
- **Pagination:** `page`, `size`, `total`, `hasMore`, with a server-side cap.
- **Separation of read models:** the unread count is a separate COUNT query from the page query.
- **Contract via tests:** a backend test pins API behaviour.
- **Environment parity:** the bug appeared on staging and production, so local reproduction mattered.
- **If this had 100x the users:** `OFFSET` pagination slows down with deep pages and a COUNT on a big table runs on every request. First fixes: an index on the sort and filter columns, cursor pagination, and caching the unread count with a short TTL or keeping a counter. Measure first (query plans, to check).

## 5. Working with AI agents
- **Spec quality:** "Find the root cause before fixing" gave a clear first step and prevented a guess-fix.
- **Context engineering:** An existing test acted as documentation. Repo docs such as `CLAUDE.md`: to check what existed.
- **Verification:** Live reproduction on the frontend. TDD with watched failures on the backend. Full suite run. The AI's own mistake (planning a backend change) was caught by reading an existing test.
- **Guardrails:** The AI was not allowed to commit or push without the developer's OK, and it fetched before every push. This avoids pushing over teammates' work and keeps the human accountable for what ships.
- **Habit to keep:** root cause first, then fix, then show before and after.
- **Habit to change:** add a frontend test so "live reproduction" is not the only safety net.

## 6. Keywords
| Term | Meaning | Where it appeared |
|---|---|---|
| Full replace (PUT) | Request overwrites the whole resource | Publish bug |
| PATCH | Partial update | Alternative fix |
| Root cause analysis | Finding why, not only where | Lesson 1 |
| Regression | An old behaviour that breaks | Publish check, unpublish check |
| TDD | Write the failing test first | Pagination tests |
| Pagination | Returning a list in pages | What's New feed |
| Clamping | Forcing a value into allowed bounds | `size` max 50 |
| `hasMore` | Flag telling the client more pages exist | Feed response |
| Offset vs cursor | Two pagination styles | 100x paragraph |
| Flyway | DB migration tool | DB service |
| Shared component | One UI part reused across pages | `ListPager` |
| Guardrail | A limit set on the agent | No commit/push without OK |

## 7. Next to learn
1. **REST update semantics.** Resource: RFC 9110 section on PUT and PATCH (official HTTP spec). Exercise: list every PUT in the DB service and check whether the frontend always sends the full object (to check).
2. **Pagination styles.** Resource: a database guide on keyset pagination (for example the Postgres docs on `LIMIT`/`OFFSET` and a keyset article). Exercise: write a cursor version of the feed query and compare plans with `EXPLAIN`.
3. **Frontend testing with Vitest.** Resource: Vitest official "Getting Started". Exercise: write a test that fails on the old `handleQuickPublishToggle` payload.
4. **Agent workflows.** Resource: the Claude Code docs on memory and `CLAUDE.md`. Exercise: add a short repo note "PUT is full replace; check backend tests before changing it".

*Facts marked to check were not verified in the code.*

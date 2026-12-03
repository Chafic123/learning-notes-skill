---
name: learning-notes
description: Use when a task, ticket, feature, bug fix, design, analysis, security review or investigation is finished and the user asks to "add to notes", "write what I learned", "learning notes", "update my notes", "explain what this taught me", or wants a OneNote / Notion / Obsidian page of lessons from the work just done. Works for any role (developer, designer, security, product, business/MBA, data) and any level (intern to senior).
---

# Learning Notes

## Overview

Turn the work just done into a page a senior colleague would write to teach the person who did it, so they grow in their role in the era where we work **with AI agents**: the person designs, directs and verifies, the agent produces.

**Core principle:** teach from what *actually happened* in this work, then generalize to the profession. Real evidence first, theory second. Never invent a fact.

Three inputs shape every page:
- **The feature / work** decides *which lenses* the page covers (what the work touched).
- **The role** decides the *angle* (how each lens is told) and adds the role's home lens.
- **The level** decides the *depth* (how much is defined, how far trade-offs go).

## Workflow

1. **Load the profile** (`references/profile.md`): role, level, goal, notes language, notes folder. If there is none, ask its questions once, save it, then continue.
2. **Collect evidence** (read, don't guess) from whatever the work produced: the session (requests, decisions, wrong turns, the AI's own mistakes, corrections), code and commits, tickets, documents, designs, specs, meeting notes. Mark anything not verified as **"to check"**.
3. **Map the systems the work ran through** (changed or depended on: e.g. a RAG service, an AI agent, a payment flow, auth). Read their code and docs: they become the "Systems you worked with" section, the reader's full study guide for each one.
4. **Pick the lenses** (`references/lenses.md`): every lens the work touched, plus the role's home lens; keep the 2–4 that carry the most real lessons.
5. **Set the depth** from `references/levels.md`.
6. **Choose the page type**: `lessons` (after a task, default), `onboarding` (a new project, team or domain), `deep-dive` (one topic in depth).
7. **Fill the page contract** (`references/page-contract.md`): core sections always, in order, plus one section per chosen lens. Write in the profile's notes language; keep code, commands and product names as they are.
8. **Privacy pass** (below). Always.
9. **Write the Markdown**, then render the HTML: `python3 scripts/md_to_html.py <page.md>` (no dependencies; inline styles and tables, because OneNote and Word drop CSS classes on paste).
10. **Save** both files in the profile's notes folder (default `~/Documents/learning-notes/`, or `$LEARNING_NOTES_DIR`), named `YYYY-MM-DD-<page-type>-<short-topic>`. Never a temp folder.
11. **Open** the HTML (`open` / `xdg-open` / `start`) and tell the user in 3 lines: where it is, how to paste (select all → copy → paste into a new page), and the section titles.

## Voice

- A senior colleague in the person's own field: direct, concrete, kind, no hype. See `examples/lessons-example.md` for depth and tone.
- Tie each concept to the exact moment it appeared ("we saw this when the publish button sent a partial payload").
- Explain **trade-offs**: why this choice, what the alternative was, what it costs.
- Short sentences. Tables for comparisons. Code or formulas only when they are the lesson.
- Define a term the first time it appears (more often at lower levels, see `references/levels.md`).

## Privacy (always)

Remove or replace, in both files:
- Secrets: API keys, tokens, passwords, connection strings, signed URLs, OTPs, internal service tokens, even local placeholders.
- Personal data: customer names, phone numbers, emails, message contents of real users.
- Colleagues: describe the work ("a teammate's branch", "a test written by the tech lead" → "a teammate's test"), not the person, unless the user asks to name them.

**Default is private notes.** Only **if the user says the notes are for sharing or publishing** (team wiki, social media, blog), also generalize company, client and product names, internal URLs, ticket keys and repo names into neutral descriptions. Keep the substance true and useful.

## Quick reference

| User says | Page type | Must include |
|---|---|---|
| "add to notes" after a task | `lessons` | the systems the work ran through, the lenses it touched, root causes, rules, how we worked with the AI |
| "explain this project / team / domain" | `onboarding` | map of the system or domain, who does what, how to work in it, keywords |
| "teach me X from this work" | `deep-dive` | how *this* work does it, the field's options and trade-offs, a learning path |
| "notes for an intern / for a senior" | any | depth from that level, not the profile's |
| "I'm a designer / in security / an MBA…" | any | that role's angle and home lens |

## Common mistakes

| Mistake | Fix |
|---|---|
| Teaching only the bug, not the system it lives in (e.g. a memory bug without the RAG pipeline) | "Systems you worked with": the project's real pipeline, concepts and keywords |
| Same engineering sections for every role | Lenses come from the work + role (step 3) |
| A lens with no real event behind it | Drop it; every section cites something that happened |
| Generic textbook content | Tie each point to the work; theory follows the example |
| Inventing facts | Read the evidence; otherwise "to check" |
| Only the happy path | Include wrong turns, reverted plans, the AI's mistakes and how they were caught |
| Notes in a temp folder, or a token / phone number in the page | Step 9; privacy pass on both files |
| Skipping the AI-agent angle | "Working with AI agents" is a core section on every page |

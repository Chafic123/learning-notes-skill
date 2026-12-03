# learning-notes

**A Claude Code skill that turns the work you just finished into the page a senior colleague would write to teach you.**

You fix a bug, ship a feature, review a design or analyse a risk with an AI agent. Then you type `/learning-notes`, and you get a OneNote / Notion / Obsidian page that teaches:

- **what happened**, the concept behind it and the rule to remember;
- **the systems you touched, as your project builds them**: the pipeline step by step, the keywords to master, this project's choices vs the industry's options, and where to read next in the repo;
- **how you worked with the AI**: what made it effective, what it got wrong, how it was caught.

It works for **any role** (developer, AI engineer, designer, cybersecurity, product, business / MBA, data) and **any level** (intern to senior).

## Why

In the AI-agent era, the agent writes most of the output. Your job is to design, direct and verify, and to keep learning from work you didn't type yourself. This skill makes every task a lesson, grounded in your real code and decisions, not in textbook examples.

## How it decides what to teach

| Input | Decides | Example |
|---|---|---|
| **The work** | which systems and lenses the page covers | a chat-memory bug → the whole RAG pipeline + the AI lens |
| **Your role** | the angle, plus your home lens | a designer gets UX first; an MBA gets cost, risk and a decision memo |
| **Your level** | the depth | an intern gets every term defined; a senior gets trade-offs, scale and team impact |

The lenses are Engineering, AI, Design / UX, Security, Product, Business and Data. A page uses the 2–4 that the work actually touched.

## Install

```bash
git clone https://github.com/<your-username>/learning-notes-skill.git
cp -r learning-notes-skill/learning-notes ~/.claude/skills/
```

Start a new Claude Code session. The skill appears when you type `/`. To install it for one project only, copy the folder into `<repo>/.claude/skills/` instead.

## Use

At the end of a task, type `/learning-notes` or just say **"add to notes"**.

- First run: it asks 5 quick questions (role, level, goal, notes language, notes folder) and saves them in `profile.md` in your notes folder.
- "explain this project / team" makes an **onboarding** page; "teach me RAG from this work" makes a **deep-dive**.
- Override per page: "notes for an intern", "write it for a security analyst", "in Arabic".
- "add to notes, I'll share this": names, internal URLs and ticket keys are generalized.

Each page is saved as `.md` plus `.html` in your notes folder (default `~/Documents/learning-notes/`, or `$LEARNING_NOTES_DIR`). To put it in OneNote or Word: open the `.html`, select all, copy, paste. The styling is inline, so it survives the paste.

## What every page contains

1. **Lessons**: what happened → concept → rule → how we worked with the AI
2. **Systems you worked with**: how this project builds them, step by step, plus keywords and trade-offs
3. **Lens sections**: the 2–4 lenses the work touched
4. **Working with AI agents**: instructions, context, verification, guardrails
5. **Keywords**
6. **Next to learn**: resources and exercises based on your work

## Principles

- **Evidence first.** Written from your session, code, tickets and docs. Anything it couldn't verify is marked *to check*, never invented.
- **Privacy by default.** Secrets, tokens, personal data and colleagues' names are always removed.
- **Trade-offs over definitions.** Every choice comes with why this, what else, and what it costs.

## Repository layout

```
learning-notes/                 ← copy this folder into ~/.claude/skills/
  SKILL.md                      the instructions the agent follows
  references/page-contract.md   the page sections and their order
  references/lenses.md          the 7 lenses: when each applies, what it covers
  references/levels.md          depth for intern / junior / mid / senior
  references/profile.md         first-run questions and profile format
  assets/template.html          page shell
  scripts/md_to_html.py         Markdown → OneNote-ready HTML (no dependencies)
  examples/lessons-example.md   a real, anonymized page for depth and tone
  evals/evals.json              7 scenarios to re-check the skill after edits
```

## Contributing

Edit the skill, then run the scenarios in `learning-notes/evals/evals.json` with a fresh agent and check that every listed check still passes. New roles or lenses are welcome: add the lens to `references/lenses.md` and a scenario to `evals.json`.

## License

MIT, see [LICENSE](LICENSE).

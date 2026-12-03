# Page contract

Core sections always appear, in this order. "Systems you worked with" comes right after "Lessons"; lens sections go between it and "Working with AI agents", one per chosen lens (`lenses.md`). If a core section has nothing new, write "Nothing new this time." so the reader knows it was checked.

## Header (core)
- Title: `<page type>: <topic>`, date, the project or domain in one phrase.
- One line: "What we did", in plain words.
- One line: "Written for: <role>, <level>" (from the profile or the request).

## 1. Lessons (core)
2–6 lessons. Each one, in this order:
1. **What happened:** 2–4 concrete sentences (symptom or situation, where, how it was found).
2. **Concept:** the underlying idea, named with the field's term (e.g. "PUT is a full replace", "least privilege", "design consistency").
3. **Rule:** one line, imperative, written as a Markdown quote `> **Rule:** ...` so it renders as a box.
4. **How we worked with the AI:** what the person asked, checked or corrected (a line starting with `**How we worked with the AI:**`).

## Systems you worked with (core)
Teach the systems, technologies and features the work **ran through**, as THIS project builds them, so the reader understands the whole thing, not only the part that broke. Pick 1–3: what the work changed, and what it depended on (e.g. a bug in chat memory → the RAG service it feeds; a webhook fix → the messaging pipeline; a pricing change → the billing system).

For each system, read its code and docs first (repo `README`, `CLAUDE.md`, `docs/`, the modules involved), then write:
1. **What it is**, in two lines, for the reader's level.
2. **How this project does it, step by step**: the pipeline or flow as numbered steps (or an ASCII diagram) with the real module, file or service names.
3. **Concepts and keywords to master**: a table (term · plain meaning · where it lives in this project). This is the reader's study list for the system: include the field's core vocabulary even where this work didn't touch it.
4. **This project's choices vs the field's options**: a table (decision · this project · common alternatives · trade-off).
5. **Where to read next in the repo**: 2–4 paths.

If the system can't be read (no access), say so and mark the steps "to check" rather than describing a generic version as if it were the project's.

## 2…n. One section per chosen lens
Title: the lens name (e.g. "Engineering", "Security", "Business"). Follow that lens's "Cover" list in `lenses.md`, from the role's angle, at the level's depth. Every point cites the real work.

## Working with AI agents (core)
The person designs, directs and verifies; the agent produces. Cover what applied:
- **Instructions:** what made the request or spec clear or unclear.
- **Context:** which documents, tickets or context files made the agent effective, and what was missing.
- **Verification:** tests, reproductions, reviews; the AI's mistakes and how they were caught.
- **Guardrails:** what the agent was not allowed to do (production, publishing, deleting, sending) and why.
- One habit to keep, one to change.

## Keywords (core)
Table: term · plain meaning · where it appeared. 5–20 rows, only terms from the work, more at lower levels.

## Next to learn (core)
2–4 items, ordered, each with one concrete resource (book chapter, official guide, internal doc) and a small exercise based on this work, matched to the level and the goal in the profile.

## Footer
"Facts marked *to check* were not verified."

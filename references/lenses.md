# Lenses

A lens is a section of the page that teaches the work from one discipline's point of view.

## How to pick

1. **From the work** (primary): list every lens whose signals appear in the evidence below. The feature decides: an opt-out feature touches Security (consent), Product (user control), Business (compliance), and Engineering if it was built.
2. **From the role**: always include the role's home lens (table at the end), even if thin; then tell every chosen lens from that role's angle.
3. **Keep 2–4 lenses**, the ones with the most real lessons. A lens with no real event behind it is dropped, not padded.

## The lenses

### Engineering
- **Signals:** code, bugs, APIs, databases, migrations, deploys, tests, performance.
- **Cover:** where the change sits in the system (a small ASCII diagram); how to run, test, debug and inspect each part touched (commands, logs, read-only data checks); one or two architecture concepts it shows (state, caching, queues, pagination, contracts, multi-tenancy, event loop…); "at 100× the users, what breaks first, and the standard fix".

### AI
- **Signals:** LLM calls, prompts, RAG, embeddings, agents, model settings, AI output quality, AI cost.
- **Cover:** what the model saw (prompt, history, context) and why it behaved that way; this work's choices vs the common alternatives (chunking, retrieval, reranking, memory, structured output, guardrails, evals), as a table if more than two; cost, latency and failure handling. If the work had no AI feature, give a short "AI angle": how AI could help or hurt this kind of work.

### Design / UX
- **Signals:** screens, flows, components, copy, consistency between pages, accessibility, RTL, empty and error states, user feedback.
- **Cover:** the user's task and where the design helped or blocked it; consistency and design-system decisions (e.g. "reuse the pager the other pages use"); accessibility and localisation; what to test with users; the trade-off between ideal and shippable.

### Security
- **Signals:** auth, permissions, tokens and secrets, personal data, consent and opt-out, tenant isolation, input validation, logs and audit, compliance rules.
- **Cover:** a mini threat model (asset, who could abuse it, how); the control that applied, or was missing (least privilege, validation, isolation, secret handling, audit); the relevant standard (OWASP, data-protection law) named plainly; "how would we detect it if it went wrong".

### Product
- **Signals:** a user problem, a feature request, a scope decision, acceptance criteria, a UX change requested mid-way, metrics, release notes.
- **Cover:** the problem and the user behind the feature; the scope trade-offs taken; how success is measured; what was learned about writing tickets and acceptance criteria; how it was communicated (release notes, announcement).

### Business
- **Signals:** cost, pricing, plans and credits, compliance and legal risk, customer impact, stakeholders, deadlines, vendor choices.
- **Cover:** the business reason for the work; cost / benefit and risk (e.g. a WhatsApp number blocked for spam vs an opt-out feature); stakeholders and how decisions were made; a 3-line decision memo a manager would write.

### Data
- **Signals:** counts, reports, dashboards, metrics, queries, data quality, migrations of data.
- **Cover:** how the number is computed and where it can be wrong (e.g. a badge counted over one page only); query shape and indexes at a level the reader can use; data quality checks; how to explain the metric to a non-technical person.

## Home lens per role

| Role | Home lens | Angle for the other lenses |
|---|---|---|
| Software developer / QA / DevOps | Engineering | how it is built, tested, run |
| AI engineer | AI | how the model and its data pipeline behave |
| Designer | Design / UX | what the user sees and does |
| Cybersecurity | Security | how it could be abused and protected |
| Product manager | Product | why it matters to users and how to scope it |
| Business / MBA / analyst | Business | cost, risk, value, decisions |
| Data analyst / scientist | Data | how numbers are produced and trusted |
| Other | ask which lens is closest | |

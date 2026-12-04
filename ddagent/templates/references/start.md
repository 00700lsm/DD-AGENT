# Start: Business Context

**Purpose:** Discover what the system is for before deriving features. Do **not** implement application business logic at this stage.

1. Read the source register, source snapshots, existing context, model, and the user's current request. Source documents may be absent in a brand-new project.
2. **No requirement document and no project direction?** Check whether the user has already described the goal or whether trustworthy existing project files reveal it. If not, ask one direct question: **"What business problem should this project solve, or what would you like to build?"** (Respond in the user's language.) Offer to attach requirements **optionally**; do not insist on a file, create placeholder requirements, or invent business context. Resume this stage after an answer.
3. If the user supplied a meaningful free-form goal but no file, work from the user's explicit description; do not fabricate `SRC-*` identifiers or pretend there is a registered source. Clearly distinguish user-provided context from repository evidence and assumptions. Registration of a written source may be suggested but is not mandatory.
4. Identify the business problem, actors, responsibilities, vocabulary, scope, business lifecycle, policy and success criteria.
5. Distinguish explicit evidence from inference. Use source IDs and locations; record unresolved policy ambiguities as `OPEN`.
6. Write/update `docs/dd/00-business-context.md`; maintain `BUS-*`, `GOAL-*`, `RULE-*` and related source links in `docs/dd/model.json`.
7. Give a brief Korean review summary, explicitly marking decisions and unresolved `OPEN` questions. When a user asked for an end-to-end business-definition task, continue to BDD only if the goal and policies are sufficiently grounded; otherwise stop for clarification.

**Completion:** A reader can explain why the product is needed, who uses it, how the business process works, and which rules are still unconfirmed.

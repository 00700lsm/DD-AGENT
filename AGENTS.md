# DD-AGENT Repository Instructions

## Language and audience (mandatory)

- **Write AI-to-AI artifacts in English.** This includes `AGENTS.md`, `SKILL.md`, agent prompts, tool instructions, handoff summaries, agent-facing work notes, and any future orchestration or status exchange documents. Keep identifiers, command syntax, paths, schemas, and source quotations unchanged.
- **Write human-facing documents in natural Korean by default.** This includes README, usage guides, design/architecture decisions, changelog, `docs/history/`, and human-reviewed business/BDD/requirements documents under `docs/dd/`. Follow the user's explicit language preference when different.
- Before committing new or revised human-facing Korean prose, apply the **actual korean-humanizer writing instructions** from [the skill](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/SKILL.md). Run `npx -y @nomadamas/k-skill@0 instruct korean-humanizer` when available, otherwise read [instruction.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/instruction.md). Do not claim the skill was applied if its instructions were not read.
- Keep meaning, facts, numbers, dates, citations, URLs, file paths, technical terms, commands, and quoted evidence unchanged. Avoid machine-translated phrasing, excessive nominalization, exaggerated claims, repetition, and cosmetic rewrites that damage technical accuracy.
- **Do not humanize or translate machine-readable records, code, test fixtures, raw source evidence, or agent-to-agent instructions.** For mixed-audience work, provide a Korean review document and a separate English agent handoff rather than combining languages inside one AI instruction.

## Decision and implementation history (mandatory)

- Record DD-AGENT design discussions, decisions, rejected options, deferrals, implementation changes, and test results as dated, topic-specific files in `docs/history/`.
- Follow `docs/history/README.md` and prefer `docs/history/TEMPLATE.md`.
- Never silently rewrite previous decisions; record corrections or superseding decisions in a new file and link them.
- Add the related history entry and update the index in the same commit as code or design changes whenever feasible.
- Clearly distinguish implemented features, design intent, and unverified behavior. Never copy customer-sensitive source documents or secrets into history.
- History is an audit trail. Current architecture is defined in `docs/architecture.md`, outstanding work in `docs/roadmap.md`, and the project-specific requirement model in `docs/dd/model.json`.

## Development conventions

- Start from business objectives and observable user behaviors. Derive features from BDD scenarios rather than inventing a feature list first.
- The **only currently shipped project Skill** is `ddagent/templates/SKILL.md + ddagent/templates/references/*.md`, installed as `dd`. It guides Start (Business Context) → BDD → SDD → DDD → Verify → EDD and provides a read-only `next` navigator. Prefer **implicit Skill selection** for relevant project work and continue unblocked stages, but pause on missing goals, material decisions, or explicit one-stage requests. This is still agent-guided, not a code-enforced state machine. Do not claim that separate stage Skills, slash commands, semantic evaluation, or an automated execution FSM exist.
- Without source documents or a clear goal, ask one direct business-purpose question; do not create invented requirements. Source files are optional. `next` recommends a stage without writes; `dd-agent check` remains structural verification, and EDD evaluates outcomes.
- Use `docs/dd/model.json` as the single machine-readable source of truth for IDs, links, statuses, and evidence references. Human-facing Markdown is for description and review, not a second structured registry.
- Compute relationships through `dd-agent graph`. Do not add a persistent graph database or ontology engine without a demonstrated need.
- Proposed execution architecture: `Route → Implement → Verify → Record` with one task FSM, and a DAG only for genuine task dependencies. This runtime is **not yet implemented**.
- Register evidence using `SRC-*`; preserve ambiguous business rules as `OPEN` until confirmed. `dd-agent check` verifies structural integrity, not business meaning.
- If parallel development is introduced later, resolve semantic conflicts explicitly and gate merges on current commit SHA and independent verification.
- Preserve user-owned files and confidential project content. Maintain backward-compatible updates where possible and keep source `SKILL.md` synchronized with generated host copies.
- Use commit subjects containing `[vMAJOR.MINOR.PATCH]`. On a release, update `VERSION` and `CHANGELOG.md` consistently.

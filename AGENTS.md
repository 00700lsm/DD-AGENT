# DD-AGENT Repository Instructions

## Language and audience (mandatory)

- **Write AI-to-AI artifacts in English.** This includes AGENTS.md, SKILL.md, agent prompts, tool instructions, handoff summaries, agent-facing work notes, and any future orchestration or status exchange documents. Keep identifiers, command syntax, paths, schemas, and source quotations unchanged.
- **Write human-facing documents in natural Korean by default.** This includes README, usage guides, design/architecture decisions, changelog, docs/history/, and human-reviewed business/BDD/requirements documents under docs/dd/. Follow the user's explicit language preference when different.
- Before committing new or revised human-facing Korean prose, apply the **actual korean-humanizer writing instructions** from [the skill](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/SKILL.md). Run npx -y @nomadamas/k-skill@0 instruct korean-humanizer when available, otherwise read [instruction.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/instruction.md). Do not claim the skill was applied if its instructions were not read.
- Keep meaning, facts, numbers, dates, citations, URLs, file paths, technical terms, commands, and quoted evidence unchanged. Avoid machine-translated phrasing, excessive nominalization, exaggerated claims, repetition, and cosmetic rewrites that damage technical accuracy.
- **Do not humanize or translate machine-readable records, code, test fixtures, raw source evidence, or agent-to-agent instructions.** For mixed-audience work, provide a Korean review document and a separate English agent handoff rather than combining languages inside one AI instruction.

## Decision and implementation history (mandatory)

- Record DD-AGENT design discussions, decisions, rejected options, deferrals, implementation changes, and test results as dated, topic-specific files in docs/history/.
- Follow docs/history/README.md and prefer docs/history/TEMPLATE.md.
- Never silently rewrite previous decisions; record corrections or superseding decisions in a new file and link them.
- Add the related history entry and update the index in the same commit as code or design changes whenever feasible.
- Clearly distinguish implemented features, design intent, and unverified behavior. Never copy customer-sensitive source documents or secrets into history.
- History is an audit trail. Current architecture is defined in docs/architecture.md, outstanding work in docs/roadmap.md, and the project-specific requirement model in docs/dd/model.json.

## Development conventions

- Start from business objectives and observable user behaviors. Derive features from BDD scenarios rather than inventing a feature list first.
- The sole advertised Skill entry point is /dd start (Codex: $dd start). Use Route → Implement → Verify → Record in ddagent/templates/flow/ and internal BDD/SDD/DDD/DES/TDD/EDD references. Prefer implicit selection and continue within scope. Ask for missing goals, keep read-only guidance read-only, run actual authorized checks and record evidence. The separate dd-agent management CLI is not a Skill command; document it separately.
- Use docs/dd/model.json as the single machine-readable source of truth for business IDs, links, statuses, and evidence references. Human-facing Markdown is for description and review, not a second structured registry. Design artifacts and implementation plans are scoped documents, not additional business registries.
- Compute relationships through dd-agent graph. Do not add a persistent graph database or ontology engine without a demonstrated need.
- Future code-enforced execution architecture: Route → Implement → Verify → Record with one task FSM, and a DAG only for genuine task dependencies. This runtime is not yet implemented.
- Register evidence using SRC-*; preserve ambiguous business rules as OPEN until confirmed. dd-agent check verifies structural integrity, not business meaning.
- Load context selectively: start from docs/dd/index.md, identify affected IDs, and retrieve only relevant document sections, model records, and source excerpts. Do not dump all docs/dd files, model.json, or source snapshots into the prompt. Use dd-agent graph --focus <ID> --depth <N> for bounded relationship context.
- If parallel development is introduced later, resolve semantic conflicts explicitly and gate merges on current commit SHA and independent verification.
- Preserve user-owned files and confidential project content. Maintain backward-compatible updates where possible and keep source SKILL.md synchronized with generated host copies.
- Use commit subjects containing [vMAJOR.MINOR.PATCH]. On a release, update VERSION and CHANGELOG.md consistently.

## Autonomous execution, HITL, and pull requests

- When the existing project settings do not contain an owner identifier, ask for it once during initial setup. Accept lowercase ASCII letters only (^[a-z]+$). Reuse the existing settings mechanism; do not create a parallel settings file or duplicate configuration. Do not ask again when the identifier is already configured.
- Treat worker hierarchy as task/worker metadata. Use lowercase identifiers and task-level branch names in the form <owner>/<worker>/<task>. Git refs cannot safely have both a parent branch and a descendant branch with the same prefix; create only the leaf task branch, not intermediate namespace branches.
- Execute requested work autonomously within the approved scope. Resolve ordinary implementation choices from user instructions, project requirements, source evidence, existing code, tests, and recorded decisions. Choose the smallest reversible option when evidence does not distinguish low-impact alternatives, and record the assumption.
- Do not ask the user to decide routine implementation details. A human decision gate is reserved for conflicting user intent, material business-policy or acceptance changes without reliable evidence, security/permission/secrets decisions, destructive or irreversible data changes, production deployment, publication, financial actions, or other consequential external side effects.
- When a human decision is required, preserve it as an explicit unresolved item (Q/OPEN when it is a business-policy question), block only the affected work, and continue independent work where safe. Never silently turn an assumption into an approved requirement.
- When the repository workflow and credentials permit the requested autonomous PR workflow, create a task branch, commit and push the work, run available verification, and open a PR. Put the summary, scope, worker/task trace, decisions and assumptions, verification commands/results, tested head SHA, and unresolved questions in the PR description. Use a Draft PR when a material human decision or required verification remains unresolved.
- Human review and merge are the final approval boundary. Never auto-merge, push implementation work directly to the protected/default branch, or delete review branches before the human review lifecycle is complete. If branch/push/PR access is unavailable, report the exact limitation; do not claim a PR exists.
- Worktree automation is deferred. Until isolated workspaces exist, do not run concurrent workers that modify the same checkout; use sequential execution or already-isolated workspaces.
- This section defines the intended workflow policy. It does not imply that a multi-worker orchestrator, task FSM, or automatic PR engine is already implemented.

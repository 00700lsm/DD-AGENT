# Route

1. Inspect the request, project structure, `docs/dd/index.md`, relevant model records, and source evidence. Classify the task as read-only guidance, discovery/design, implementation, or verification. Empty templates do not prove completion.
2. For read-only guidance, report current state, recommended next action, reason, and blockers; do not write files.
3. If neither the request nor reliable context establishes a goal, ask "What business problem should this project solve, or what would you like to build?" in the user's language. A requirements file is optional. Stop until answered.
4. For business changes, identify goals, actors, scope, lifecycle, terms, and rules. Maintain BUS/GOAL/RULE/Q records and `docs/dd/00-business-context.md` as needed.
5. Apply relevant method contracts and procedures: BDD, SDD, and DDD. Define observable acceptance checks, project-native test commands, and applicable EDD criteria before implementation. Do not run methods that do not apply.
6. Apply the DES method when the change needs technical or experience design. Inspect the existing project first, then update only applicable areas in `docs/dd/06-design.md`: architecture, data/database, API/contracts, UX/UI, infrastructure/operations, and security. Mark irrelevant areas N/A with a reason; do not force every design area.
7. Run the DES design-readiness review. Confirm that affected components, data changes, interfaces, and user-facing behavior are clear enough for the requested scope. Preserve consequential unresolved decisions as blockers and continue independent safe work.
8. Continue to Implement only if implementation was requested and the relevant scope is ready. Documentation-only tasks do not modify source code. Narrow fixes reuse existing design and requirements; do not regenerate the full foundation.
9. Route is the top-level entry point, not a requirement to reload every artifact. Read the index first, then retrieve only the documents, records, and source excerpts relevant to this request. Use `dd-agent graph --focus <ID> --depth <N>` for bounded relationship context when available. Never dump the complete model or all source snapshots into the prompt.

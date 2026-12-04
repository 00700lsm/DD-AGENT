# Route

1. Inspect the request, project, relevant model records and source evidence. Classify the task as read-only guidance, discovery/design, implementation or verification. Empty templates do not prove completion.
2. For read-only guidance, report current state, recommended next action, reason and blockers; do not write files.
3. If neither the request nor reliable context establishes a goal, ask "What business problem should this project solve, or what would you like to build?" in the user's language. A requirements file is optional. Stop until answered.
4. For business changes, identify goals, actors, scope, lifecycle, terms and rules. Maintain BUS/GOAL/RULE/Q records and docs/dd/00-business-context.md as needed.
5. Apply [BDD](../references/bdd.md), [SDD](../references/sdd.md), and [DDD](../references/ddd.md) as relevant. Establish observable acceptance checks, project-native test commands and applicable [EDD](../references/edd.md) criteria before implementation.
6. Continue to Implement only if requested and unblocked. Documentation-only tasks skip source changes. Narrow fixes use existing requirements and relevant regression checks. Verification-only tasks skip implementation unless fixing failures is requested.

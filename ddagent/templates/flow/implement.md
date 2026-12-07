# Implement

Use the relevant DDD, DES, and TDD contracts and procedures. Preserve the applicable BDD scenarios, SDD acceptance conditions, and approved design decisions.

## Plan before changing code

- For a feature or change spanning multiple components, create or update `docs/dd/07-implementation-plan.md` before implementation.
- Break work into traceable tasks with scope, related SCN/REQ/DOM IDs, design references, dependencies, acceptance criteria, and verification commands.
- Represent only real task dependencies as a DAG. Keep independent tasks independent.
- For a narrow, low-risk fix already constrained by existing design, use a short inline plan or skip the plan artifact.
- Separate execution metadata (worker, branch, PR, status) from the business model. Do not create a second business registry.

## Execute

- Load only the design sections and requirement/domain records referenced by the current task. Do not reread every foundation document for each task.
- Inspect existing code and conventions, preserve unrelated changes, derive tests from relevant SCN/REQ and domain invariants, and add unit, boundary, integration, and regression coverage as appropriate.
- Apply red → green → refactor when feasible and run actual tests. Report limitations.
- Make minimal traceable changes. Return to Route when implementation reveals a business-policy conflict, missing requirement, changed domain invariant, or design decision that materially changes scope.
- Do not add speculative features, change approved scope, or weaken tests. Do not implement for design-only requests.
- Proceed to Verify without another user command.

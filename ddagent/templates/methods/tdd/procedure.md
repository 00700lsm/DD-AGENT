# TDD procedure

Read `method.json` before applying this procedure. The manifest defines the stages, inputs, outputs, and completion contract.

## Derive checks

- Derive focused checks from SCN, REQ, and relevant domain invariants.
- Cover meaningful boundaries, failure paths, and regressions without writing tests unrelated to the requested behavior.
- Register checks as `CHK-*` and preserve traceability.

## Red

- Write or select a focused test before changing the implementation.
- Run it and inspect the failure. A setup error, missing dependency, or unrelated pre-existing failure is not valid Red evidence.
- Record the command, exit code, failure reason, and tested revision.

## Green and refactor

- Implement the smallest change that makes the focused test pass.
- Refactor only while preserving behavior. Re-run the relevant tests after refactoring.
- Never weaken or delete an acceptance test just to obtain a pass.

## Regression handoff

- Run the relevant project-native regression suite in Verify.
- If no test path is available, record NOT_RUN and the reason. Never fabricate Red/Green evidence.
- If a test exposes a missing or ambiguous requirement, return to BDD/SDD instead of guessing.

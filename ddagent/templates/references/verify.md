# Verify: Define requirements checks

**Question:** Does the implementation satisfy the specified behavior and requirements?

This stage defines **checks and expected evidence**, not automatic test execution. The CLI currently does not run application tests.

1. Read `SCN-*`, `REQ-*`, source evidence and current domain constraints.
2. Define `CHK-*` for acceptance cases, negative behavior, boundary cases and relevant regression cases.
3. Associate each check with observable expected outcomes and links such as `CHK → SCN/REQ` using `verifies`.
4. Write/update `docs/dd/04-verification.md` and `docs/dd/model.json`.
5. Mark checks `NOT_RUN` until credible evidence from an actual test run exists. Do not invent pass/fail results.
6. Stop for review.

**Output:** A traceable verification plan and missing test evidence, not a claim that code was tested.

**Difference from EDD:** Verify checks correctness against requirements. EDD assesses broader goal achievement and development quality using verified, measured evidence.

# EDD: Evaluate outcomes and process quality

**Question:** How well were the user's goals met, and how effective was the development approach?

Define criteria in Route and evaluate **metrics** in Record from actual evidence. It is not the same as checking a single feature against its acceptance criteria.

1. Read `GOAL-*`, `SCN-*`, `CHK-*`, any actual test evidence and recorded execution data.
2. Define `EVAL-*` metrics for business/behavior coverage, unresolved ambiguity, regression quality, human intervention, rework, time and cost where relevant.
3. Link evaluation criteria to checks through `EVAL → CHK` using `evaluates`, and to goals using applicable source/model references.
4. Write/update `docs/dd/05-evaluation.md` and `docs/dd/model.json`.
5. Mark unmeasured metrics `NOT_MEASURED` in data, not the record status. Separate actual evidence, assumptions and future measurement plans.
6. Return findings to the calling Flow.

**Output:** Evaluation criteria, measurement gaps and grounded findings if evidence exists. No fabricated scores or performance numbers.

**Difference from Verify:** Verify determines whether a requirement passed a check; EDD evaluates goal fulfillment and process effectiveness across checks and measurements.

# EDD procedure

Read `method.json` before applying this procedure. The manifest defines the stages, inputs, outputs, and completion contract.

## Define the evaluation plan in Route

- Start with the user's goals, not a convenient metric.
- Define evaluation questions and criteria before implementation.
- For each useful metric, state its unit, collection method, baseline, target, and evidence source when available.
- Possible dimensions include behavior coverage, unresolved ambiguity, regression quality, human intervention, rework, time, and cost. Use only dimensions relevant to the task.

## Collect measurements in Record

- Read actual verification and execution evidence.
- Record measured values with units and context.
- Mark unavailable values `NOT_MEASURED`. Do not estimate them from intuition or substitute a test pass for a business outcome.

## Evaluate outcomes

- Separate Verify, which checks requirements, from EDD, which evaluates goal fulfillment and process effectiveness across checks.
- Compare measurements with the criteria defined before implementation.
- State limitations and causal uncertainty. Do not claim an improvement without a comparable baseline.
- Update `docs/dd/05-evaluation.md` and the EVAL records in the single `model.json`.

# BDD procedure

Read `method.json` before applying this procedure. The manifest defines the stages, inputs, outputs, and completion contract; this file explains the reasoning.

## Discover business context

- Identify the business problem, actors, scope, lifecycle, vocabulary, and known rules.
- Separate source-backed facts, conversational statements, inferences, and unresolved policy choices.
- Preserve unresolved choices as `Q-*` records with `OPEN` status. Ask the user when a decision materially changes behavior.
- Update `docs/dd/00-business-context.md` and the single `model.json` only with supported information.

## Define observable scenarios

- Describe behavior from an actor's perspective. Given/When/Then is useful, but do not force it onto every document or technical task.
- Include normal, alternate, failure, cancellation, and recovery paths when they matter to the workflow.
- State the trigger and observable result. Avoid implementation details as substitutes for behavior.
- Link scenarios to their goals and preserve uncertainty instead of inventing policy.

## Review acceptance

- Compare actual behavior with the scenario's expected outcome.
- A passing test proves only what that test checks. It does not independently prove that the scenario represents the user's intent.
- Record real execution evidence and route missing or changed behavior back to Route.

Stages are reusable work units, not a separate state machine. Revisit an earlier stage when evidence changes the business meaning.

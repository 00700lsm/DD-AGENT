# BDD: Observable behavior and clarification

**Purpose:** Describe what actors do and what outcomes are observable. Do not infer features without evidence.

1. Read the reviewed Business Context and relevant source snapshots.
2. Write Given/When/Then scenarios, including normal, alternate, failure, cancellation, and recovery paths when applicable.
3. Link `SCN-*` to `GOAL-*` in `docs/dd/model.json`. Trace evidence; do not invent user approval.
4. Record policy or intent uncertainties as `Q-*` with status `OPEN`. Do not mark them `CONFIRMED` without user confirmation.
5. Update `docs/dd/01-behavior.md` and return review questions. Return findings to the calling Flow.

**Completion:** Each scenario has an actor, trigger, observable result and source or declared inference.

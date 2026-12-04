# SDD procedure

Read `method.json` before applying this procedure. The manifest defines the stages, inputs, outputs, and completion contract.

## Derive requirements

- Derive functional requirements from reviewed scenarios.
- Derive non-functional constraints directly from trusted sources or explicit user decisions.
- Give each requirement a clear scope and an observable or measurable outcome.
- Do not create requirements merely because a common product feature seems plausible.

## Define acceptance and constraints

- Specify acceptance conditions, boundaries, dependencies, and relevant quality constraints.
- Keep unresolved policy choices open. A requirement must not turn an assumption into an approved rule.
- Reuse `docs/dd/02-requirements.md`; keep IDs and links in the single `model.json`.

## Review traceability

- Every requirement should trace to a scenario or an independent trusted source.
- Identify orphaned, duplicate, contradictory, and stale requirements.
- Structural link validity is not semantic traceability. Explain exceptions and return contradictions to BDD.

SDD can be revisited after domain discovery or testing exposes a missing requirement. It is not a one-way phase.

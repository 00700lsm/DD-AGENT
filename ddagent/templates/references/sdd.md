# SDD: Requirements derived from scenarios

**Purpose:** Turn confirmed business behavior into testable requirements.

1. Review `SCN-*`, source references and unresolved `Q-*`.
2. Derive functional requirements from scenarios. Non-functional constraints may be drawn directly from trusted source evidence.
3. Assign `REQ-*` and link to `SCN-*` via `derived_from`, or cite the independent source.
4. Record scope, acceptance conditions and constraints in `docs/dd/02-requirements.md` and `docs/dd/model.json`.
5. Preserve open policies as open; do not silently upgrade unapproved rules. Return findings to the calling Flow.

**Completion:** Every requirement has traceable motivation, a clear scope, and a verifiable outcome.

# System Design procedure

Read `method.json` before applying this procedure. The contract defines selection, Flow placement, inputs, outputs, and completion criteria.

## Inspect before designing

- Read only the project files and design sections relevant to the requested change.
- Identify the existing stack, architecture, conventions, persistence, interfaces, deployment model, and constraints before proposing changes.
- Prefer extending the existing system. Do not invent a greenfield architecture or replace established technology without evidence.

## Define applicable design areas

Update `docs/dd/06-design.md` only for areas relevant to the request:

- Architecture: components, responsibilities, boundaries, dependencies, and runtime interactions.
- Data: entities/tables, keys, relationships, constraints, indexes, transactions, migration and compatibility.
- API and contracts: endpoints, request/response shapes, errors, events, and compatibility.
- UX/UI: user flows, screen states, wireframes, component behavior, accessibility, and design-system constraints.
- Infrastructure and operations: runtime, configuration, deployment, observability, reliability, and security boundaries.

Mark irrelevant areas as not applicable with a short reason. A backend-only change does not require UI design; a UI-only change does not require a new database schema.

## Preserve rationale and traceability

- Link decisions to relevant SCN, REQ, DOM, and RULE IDs in prose.
- Separate confirmed decisions, reversible assumptions, alternatives, and unresolved questions.
- Do not treat a domain model as a database schema. Translate domain invariants into persistence constraints only where appropriate.
- Do not infer UI layout from domain entities or API routes.
- Return business-policy conflicts to BDD, requirement conflicts to SDD, and domain-boundary or invariant conflicts to DDD.

## Readiness

A design is ready when the affected implementation boundary, applicable data changes, interfaces, and user-facing behavior are sufficiently clear for the requested scope. Record N/A areas and reasons. Block only work that depends on unresolved consequential decisions.


## Verify design conformance

- During Verify, compare the changed implementation with the approved design decisions that apply to the current task.
- Inspect actual schema/migrations, API contracts, UI states/components, architecture boundaries, security controls, and operational configuration only where relevant.
- Passing tests do not prove design conformance. Record material deviations, missing implementation, and unverified areas as evidence.
- A material design change returns to Route for review; an implementation defect returns to Implement.

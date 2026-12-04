# DDD procedure

Read `method.json` before applying this procedure. The manifest defines the stages, inputs, outputs, and completion contract.

## Discover domain language

- Identify business terms, concepts, ownership, lifecycle, and responsibilities.
- Keep terms consistent across business context, scenarios, requirements, and code.
- Use `DOM-*` for domain concepts and responsibilities. Do not create concepts just to fill a template.

## Map boundaries

- Draw boundaries around cohesive business responsibilities, rules, and lifecycles.
- Do not infer domain boundaries from UI screens, API routes, folders, or deployment units alone.
- Avoid adding aggregates, services, or layers without a business or consistency reason.

## Define invariants

- Express rules that must remain true across valid operations and lifecycle transitions.
- Use `RULE-*` and link the rule to its motivating requirements, scenarios, or source evidence.
- If an invariant contradicts observable behavior or a requirement, report the conflict and revisit BDD/SDD. Do not silently choose one.

Domain discovery may change the interpretation of earlier scenarios. Feed those findings back rather than forcing a linear pipeline.

# Next: Project navigation (read-only)

**Purpose:** Answer "What should I do next?" or "What is missing?" without being mistaken for `dd-agent check` or EDD.

1. Read `docs/dd/model.json`, `docs/dd/index.md`, any existing stage documents, `docs/dd/source-index.md`, and `.dd-agent/manifest.json` if present. Review the user's current request.
2. Check evidence and completeness rather than just file existence. A generated empty template, a record ID, or a `CONFIRMED` label alone **does not** prove a stage is complete. Treat gaps, conflicting policy and unresolved `Q-*` as blockers when they affect the next step.
3. Select **one** recommended next stage and explain why:
   - No clear goal, actor, or usable project context: **start**; ask one concrete question if the project has no context.
   - Goal and rules understood, but observable user behavior unclear: **bdd**.
   - Behavior documented but functional/nonfunctional requirements missing: **sdd**.
   - Domain responsibilities/invariants unresolved: **ddd** (or return to BDD/SDD if inconsistent).
   - Requirements defined but no observable checks or test plan: **verify**.
   - Checks exist and broader goals/efficiency criteria are missing: **edd**.
   - Every planned document has grounded content: report **ready for review**, not an invented code-implementation stage.
4. If the user's requested task is narrower, honor it even if earlier stages are incomplete, but disclose blockers. Do not silently approve assumptions, claim tests passed, or invent measurements.
5. Return a compact Korean answer: **current stage → recommended next stage → reason → blocker / one question if needed → optional chat invocation** (e.g. `/dd bdd` or `$dd bdd`).
6. **No writes.** Do not modify `docs/dd/model.json`, `docs/dd/*.md`, user files, or run code as part of `next`. Only explain the next move. `dd-agent check` handles structure; EDD handles outcome and process evaluation.

This is **AI-guided assessment**, not deterministic CLI status or a guaranteed autonomous scheduler.

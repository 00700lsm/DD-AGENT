# Verify

1. Read relevant BDD, SDD, and TDD method contracts. Trace affected SCN/REQ to CHK and observable acceptance checks. Review domain invariants and regression risks.
2. Run relevant authorized project-native tests, build, lint and static checks. Capture commands, exit codes, results and tested revision (commit SHA plus working-tree identity or another truthful identifier).
3. Run the separate management CLI `dd-agent check` from the project root when installed. If uv is available and remote execution is permitted, use `uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check` with a trusted pinned revision when known. Otherwise report NOT_RUN. This checks source/model structure and installed method-contract structure, not business semantics or application behavior.
4. Record evidence in docs/dd/04-verification.md and CHK data. PASS/FAIL/NOT_RUN are data values, not top-level record statuses. Documentation-only tasks use applicable document checks.
5. On failure return to Implement only within authorized scope; on unclear policy return to Route. Stop for blockers or repeated failure. Never weaken tests.
6. Proceed to Record with real evidence. Failed acceptance or missing mandatory checks preclude verified completion.

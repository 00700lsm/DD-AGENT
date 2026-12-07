# Verify

1. Identify the changed task and its related SCN, REQ, DOM, RULE, design decisions, and CHK records. Read only the corresponding sections and evidence; do not load the entire project specification by default.
2. Read relevant BDD, SDD, DES, and TDD method contracts. Trace affected behavior and requirements to observable acceptance checks. Review applicable design constraints, domain invariants, and regression risks.
3. Run authorized project-native tests, build, lint, static checks, and applicable UI/API/data checks. Capture commands, exit codes, results, and tested revision (commit SHA plus working-tree identity or another truthful identifier).
4. Run the separate management CLI `dd-agent check` from the project root when installed. If uv is available and remote execution is permitted, use `uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check` with a trusted pinned revision when known. Otherwise report NOT_RUN. This checks source/model structure and installed method-contract structure, not business meaning or application behavior.
5. Record evidence in `docs/dd/04-verification.md` and CHK data. PASS/FAIL/NOT_RUN are data values, not top-level record statuses. Documentation-only tasks use applicable document checks.
6. On failure return to Implement only within authorized scope; on unclear business policy return to Route. Stop for blockers or repeated failure. Never weaken tests.
7. Proceed to Record with real evidence. Failed acceptance or missing mandatory checks preclude verified completion.

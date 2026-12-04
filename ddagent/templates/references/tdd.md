# TDD: Test-driven implementation

- Derive tests from BDD/REQ and complement them with relevant unit, integration, boundary and regression cases.
- When feasible, write a focused failing test, run it, implement the minimal change, rerun and refactor. The first failure must be for the intended reason.
- Use existing frameworks. Record NOT_RUN and why if blocked; never fabricate red/green evidence.
- Link CHK records to SCN/REQ using verifies; store real evidence in data.
- Revisit requirements if new cases change business behavior. Final checks are handled by flow/verify.md.

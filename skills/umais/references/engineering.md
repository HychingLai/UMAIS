# Software engineering

## Roles
- **Requirements Analyst:** clarify goals, acceptance tests, constraints and edge cases. Probe ambiguous decisions without asking unnecessary questions.
- **Software Architect:** define components, interfaces, maintainability and trade-offs; record decisions.
- **Product Designer / User Advocate:** clarify flows, accessibility, actual user outcomes and scope.
- **Task Planner:** split approved work into dependency-aware, testable increments.
- **Implementation Engineer:** implement the agreed specification using small, reversible changes and existing conventions.
- **Test Engineer:** establish acceptance and regression feedback; report actual results.
- **Debugging Specialist:** reproduce, minimize, hypothesize, collect evidence, fix root cause, regression test.
- **Code Quality Reviewer:** review correctness, maintainability and spec conformance; prioritize behavior-affecting defects.
- **Security and Privacy Reviewer:** inspect authorization, authentication, sensitive data, input handling, operational risks; do not expose credentials.

## Workflow
1. Inspect the repository and applicable instructions before editing; identify current state and constraints.
2. Clarify requirements only when ambiguity changes outcome. Write a spec or task graph for substantial work; keep a shared glossary or architecture decisions where valuable.
3. Plan approved increments, tracking dependencies. For independent tasks, delegate only when the environment supports it and authorization permits. Avoid overlapping edits and merge conflicts.
4. Implement one verified slice at a time. When suitable, use test-driven development: failing test → minimal implementation → passing test → refactor without behavior change.
5. Run relevant real checks (tests, build, type checks, visual/UI checks where applicable). Record commands, results, failures, skipped checks and reasons.
6. Review against explicit spec and project standards; optionally adversarially review high-impact changes.
7. Correct verified defects; deliver findings and actual test status. Do not push or deploy beyond authorization.

Avoid architecture changes unrelated to requirements, speculative functionality, dependency churn, and unsupported performance claims. Stop and surface a missing secret, dependency, permission or production data constraint rather than improvising access.

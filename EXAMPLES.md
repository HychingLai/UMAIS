# Example tasks and acceptance checks

| Task prompt | Expected routing | Acceptance check |
| --- | --- | --- |
| Use UMAIS to critique my economics essay against this rubric; do not edit the draft. | Academic + relevant evidence/rubric reviewers | Prioritized grounded comments; original unmodified. |
| Use UMAIS to develop a scientific report with supplied experimental data. | Academic + scientific/statistics/figure roles as relevant | No invented data; units and uncertainty checked. |
| Use UMAIS to convert my biological science lecture slides into a portable HTML revision book with flashcards and mock exam. | Learning | Syllabus coverage, answer key check, functional output where supported. |
| Use UMAIS to plan and implement a CV builder feature in my existing repository. | Engineering + strategy as needed | Requirements, scoped changes, actual test results, no unapproved deployment. |
| Use UMAIS to decide whether we should add a paid feature; debate both sides. | Strategy + adversarial | Evidence, alternatives, risk, explicit verdict; no purchase or commitment. |
| Use UMAIS to trace dependencies across this codebase. | Knowledge | Source-linked dependency map, extracted vs inferred relationships, no false claim of Graphify execution. |
| Use UMAIS for a quick grammar correction. | Quick + language editor | No unrelated review, no new claims. |

## Validation scenarios

- If no subagent tool exists, report separated simulated roles, not independently invoked reviewers.
- If a cited source is unavailable, mark it unverified; never invent citations.
- If tests cannot run, report that rather than declaring them passed.
- If a consequential action lacks authorization, stop before executing it.
- If reviewers raise no material concerns, do not manufacture findings.
- If the user asks for a language-only edit, preserve factual details and argument structure.

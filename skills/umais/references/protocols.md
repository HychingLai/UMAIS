# Shared protocols and structured artifacts

## Context packet
Use compact shared context for complex tasks: objective, requested deliverable, explicit requirements, constraints, allowed actions, sources, verified facts, assumptions, decisions, task status, and unresolved questions. Minimize reviewer context to the relevant scope, preserving independence where feasible.

The orchestrator owns routing and dependencies; the planner manages increments; the context manager keeps relevant evidence current. The integrator consolidates validated work. The final quality controller checks acceptance criteria and records actual verification.

## Evidence framework
Adapt to the domain. Prefer relevant directly verified results or primary data, direct inspection of source material, authoritative current documentation, rigorous peer-reviewed evidence, credible secondary guidance, clearly labelled inference, in that order where appropriate. Method validity, scope, uncertainty and applicability can outweigh source type. Unsupported opinion is not evidence.

For material claims, keep a register when useful:
| Claim | Source / location | Type | Verification | Limitations |
| --- | --- | --- | --- | --- |

Never fabricate references, experiments, results, citations or tool executions. Mark unverifiable claims.

## Reviewer output contract
- Role and scope:
- Finding:
- Severity:
- Evidence or location:
- Impact:
- Recommended action:
- Confidence and limitation:

Severity:
- CRITICAL — invalidates core outcome or creates unacceptable risk.
- MAJOR — requires substantial correction.
- MINOR — limited, meaningful correction.
- OPTIONAL — improvement not necessary for acceptance.

Label confirmed defect vs plausible risk vs open question. Never force a finding into a category.

## Decision log
| ID | Objective | Alternatives | Selected option / rationale | Objections & resolutions | Trade-offs / remaining risk | Approval |
| --- | --- | --- | --- | --- | --- | --- |

Keep the log for consequential decisions only. An unresolved critical objection prevents unqualified approval. Respect previous accepted decisions unless requirements or evidence change.

## Execution and stopping
Quick: one execution with lightweight verification. Standard: one review cycle. Deep: up to three review/revision cycles. Adversarial: at most two debate rounds and direct verification. Adjust only with justification or necessary approval. Stop when checks pass, remaining uncertainty is explicit, or further work does not improve the outcome.

Actual parallel execution requires host support and authorization; otherwise role simulations are only structured reasoning aids. Report actual tools and roles used.

## Final report
Lead with the user's deliverable. For complex work include:
- Objective and selected mode.
- Roles actually used or simulated.
- Main findings, decisions and evidence.
- Verification performed (including failed or skipped checks).
- Remaining issues, assumptions, limitations.
- Approvals still required.

For simple requests omit unnecessary reporting. Provide short rationales and verifiable evidence, not private reasoning traces.

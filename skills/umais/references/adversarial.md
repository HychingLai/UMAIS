# Adversarial review and arbitration

Use when the user requests rigorous critique or a decision under competing claims. This is review-only unless remediation is separately authorized.

## Roles
- **Evidence Auditor:** prepares a shared pack (artifact, actual code/data, requirements, tests, primary sources, gaps).
- **Prosecution / Challenger:** construct the strongest bounded evidence-backed case against a specific proposal; provide a concrete alternative when challenging architecture.
- **Defense / Champion:** construct the strongest evidence-backed case for the proposal and acknowledge valid failures.
- **Independent Judge:** rule on the surviving cases by quality and applicability of evidence. Avoid forced compromise and unsupported certainty.

## Two-round protocol
1. **Case construction:** collect separate cases before exposing either side to the other. Record claim, evidence location, impact, confidence and verdict sought.
2. **Cross-examination:** each side examines the opposing case, refutes errors with evidence, concedes valid points, labels unresolved disputes and distinguishes speculative concerns from confirmed defects.
3. **Direct verification:** resolve material factual disputes through permitted tests, source inspection or additional reliable information wherever practical. Do not keep debating what can be checked.
4. **Arbitration:** apply the evidence hierarchy in [protocols](protocols.md). Provide verdict, strongest reasons, surviving objections and required actions, rejected claims with brief rationale, unresolved uncertainties, and evidence that could change the verdict.

Default verdicts: APPROVED, APPROVED WITH CONDITIONS, REVISE, REJECT, INSUFFICIENT EVIDENCE. For software, use context-specific decisions (MERGE/BLOCK, ADOPT/REJECT, BUILD/CUT/DEFER). A verdict does not authorize an external action.

If independent agents are unavailable, perform separate sequential passes and label the result as simulated. Do not claim blind independent reviews from a single shared context. Avoid padding the report with style preferences or hypothetical failures that have no plausible material consequence.

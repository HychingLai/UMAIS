# Strategic design and multi-role brainstorming

## Roles and strict boundaries
- **Primary Designer:** clarify and lock objectives, propose alternatives, create initial design, revise and maintain the decision log. Cannot approve its own design in a purported independent review.
- **Skeptic:** challenge assumptions, identify failure scenarios, ambiguity and material edge cases. Stay inside scope; do not add unrelated features.
- **Constraint Guardian:** evaluate budget, timing, feasibility, performance, reliability, security, privacy, maintenance and operating cost; flag violations.
- **User Advocate:** assess usability, accessibility, cognitive burden, user expectation and confusing defaults.
- **Simplification Specialist (optional):** propose a specific smaller scope that preserves essential objectives.
- **Integrator / Arbiter:** assess objections, require revisions, accept or reject objections with rationale, and issue disposition. Do not invent requirements or reopen locked decisions without cause.

## Sequential design review
1. Confirm or document requirements, assumptions, acceptance criteria, ownership and constraints. The lead proposes a design and starts the decision log.
2. Review in order: skeptic → constraint guardian → user advocate. Each reviewer addresses their scope; the lead answers each substantive objection, revises where warranted, and records the rationale.
3. Add a simplification pass only if complexity materially affects the solution.
4. The arbiter consolidates the chosen design, unresolved objections, risks and trade-offs. Use APPROVED, APPROVED WITH CONDITIONS, REVISE, REJECT or INSUFFICIENT EVIDENCE.
5. Stop within the review budget. Document unresolved material issues and do not claim independent approval if reviewers were merely role simulations. Obtain required human authorization before consequential execution.

Use adversarial review if the core dispute needs a committed pro/con debate.

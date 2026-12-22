# UMAIS — Universal Multi-Agent Intelligence System

A supervised, modular agent workflow for Google Antigravity and other compatible agent environments. UMAIS routes complex work to the smallest effective team, from research and academic writing to learning materials, software engineering, strategic design and adversarial evaluation.

## Quick start

- **Prompt-only:** Copy [MASTER_PROMPT.md](MASTER_PROMPT.md) into your agent as a project instruction or conversation prompt.
- **Agent Skill:** Copy the entire [skills/umais](skills/umais) directory into the supported skills location of your Antigravity installation (consult its current documentation; for installations that discover project-local `.agents/skills/`, the destination is `.agents/skills/umais/`). Keep all reference files alongside `SKILL.md`.
- Explicitly ask the agent to use `umais` and specify your task, desired depth and deliverable.

UMAIS is a set of instructions, not a standalone execution engine. It does not install dependencies, create actual independent agents, build a knowledge graph or generate checked interactive textbooks unless the host has the necessary capabilities and authorization.

## Modules

| Module | Purpose |
| --- | --- |
| [Core skill](skills/umais/SKILL.md) | Routing, execution and human approval |
| [Knowledge and research](skills/umais/references/knowledge.md) | Grounded evidence, knowledge graphs, source checks |
| [Academic writing](skills/umais/references/academic.md) | Argument development, review, scientific checks and language editing |
| [Engineering](skills/umais/references/engineering.md) | Requirements, architecture, development, tests and debugging |
| [Learning](skills/umais/references/learning.md) | Interactive study materials, assessments and feedback |
| [Strategy and design](skills/umais/references/strategy.md) | Constrained design review and decision logs |
| [Adversarial review](skills/umais/references/adversarial.md) | Independent cases, cross-examination, evidence-based verdict |
| [Quality protocols and templates](skills/umais/references/protocols.md) | Evidence, review severity, context, decisions and output |
| [Integration notes](skills/umais/references/integrations.md) | Optional upstream tools and compatibility |
| [Examples](EXAMPLES.md) | Sample invocations and acceptance checks |

## Design

```mermaid
flowchart TD
    A[Human supervisor] --> B[Orchestrator]
    B --> C[Clarify and verify context]
    C --> D{Select task module}
    D --> E[Academic]
    D --> F[Engineering]
    D --> G[Learning]
    D --> H[Strategy]
    D --> I[Knowledge]
    E --> J[Proportionate independent review]
    F --> J
    G --> J
    H --> J
    I --> J
    J --> K[Integrate and validate]
    K --> L[Deliver or request approval]
```

Quick, Standard, Deep, Adversarial and Learning modes control review depth. An agent must distinguish real delegated work from simulated role passes. The user retains control over consequential actions.

## Attribution and scope

UMAIS is an independently authored synthesis of workflow ideas, not a fork or a bundled copy of the projects below. See [integration notes](skills/umais/references/integrations.md) for all eight inspirations and dependency boundaries. Third-party components retain their own licenses and terms. No third-party code or templates are bundled. The repository owner has not yet selected a license for UMAIS itself.

**Status:** Initial prompt-and-skill release. Structure is intended for compatible Agent Skills hosts; full Antigravity integration and runtime behavior have not been independently tested.

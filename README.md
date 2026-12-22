# UMAIS — Universal Multi-Agent Intelligence System

A supervised, modular agent workflow for Google Antigravity and other compatible agent environments. UMAIS routes complex work to the smallest effective team, from research and academic writing to learning materials, software engineering, strategic design and adversarial evaluation.

## Quick start

**Option A — Antigravity (workspace):** Clone this repository and open its root as a workspace. The [discovery manifest](.agents/skills.json) registers its seven skill packages for Antigravity versions that support discovery manifests. In the CLI, run `/skills reload` after adding skills; use a new conversation or the IDE's Customizations panel if needed.

```bash
git clone https://github.com/HychingLai/UMAIS.git
cd UMAIS
```

**Option B — Install in another workspace:** Copy the desired complete folders from `skills/` into `<workspace-root>/.agents/skills/` (create the destination if missing). The router needs its bundled `references/` directory; each focused skill is self-contained. For global installation on supported current Antigravity clients, copy selected folders to `~/.gemini/config/skills/`. Do not overwrite an existing skill without inspecting it first. Consult the [official skill documentation](https://antigravity.google/docs/skills/) and [customization discovery guide](https://antigravity.google/docs/customization-discovery/) for version-specific behavior.

**Option C — Prompt-only:** Copy [MASTER_PROMPT.md](MASTER_PROMPT.md) into your agent as a project instruction or conversation prompt; no skill installation is necessary.

Use `/umais` for explicitly multi-domain work wherever slash skills are supported, or request the skill by name in natural language. For one domain use its focused entry point below. Specify your task, desired depth and deliverable.

UMAIS is a set of instructions, not a standalone execution engine. It does not install dependencies, create actual independent agents, build a knowledge graph or generate checked interactive textbooks unless the host has the necessary capabilities and authorization.

## Focused skill entry points

| Skill | Use for |
| --- | --- |
| [`umais-knowledge`](skills/umais-knowledge/SKILL.md) | Knowledge and research |
| [`umais-academic`](skills/umais-academic/SKILL.md) | Academic writing and scientific review |
| [`umais-engineering`](skills/umais-engineering/SKILL.md) | Software engineering |
| [`umais-learning`](skills/umais-learning/SKILL.md) | Interactive learning and education |
| [`umais-strategy`](skills/umais-strategy/SKILL.md) | Strategic design and multi-role brainstorming |
| [`umais-adversarial`](skills/umais-adversarial/SKILL.md) | Adversarial review and arbitration |

These six focused skills do not require the router or each other. The router keeps the full reference library, and combining modules is its responsibility when requested.

## Core modules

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

## Validation

Run `python3 scripts/validate_skills.py` from the repository root (Python 3.8+; standard library only). It checks skill discovery configuration, metadata, size, local references and consistency between standalone modules and canonical domain instructions. See [EXAMPLES.md](EXAMPLES.md) for manual behavior checks. A successful static validation is not a runtime test in Antigravity.

See [CHANGELOG.md](CHANGELOG.md) for the development history.

**Status:** The repository structure and documentation are intended for compatible Agent Skills hosts. Live Antigravity discovery, agent delegation and runtime behavior have not been independently tested.

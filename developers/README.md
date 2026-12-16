# Developers — AI development team

> **Canonical AU/1:** [Autonomous Unit](../AUTONOMOUS-UNIT.md) takes precedence: each Unit has its own local answering LLM and private host-local database; local execution first, peer answers only when needed. No mandatory shared knowledge database or distributed inference. Shared task metadata is not shared employee memory.

> [DUNA/1 — Departmental Unit Network](../DEPARTMENTAL-UNIT-NETWORK.md): independent professional pools, capability routing, per-department load balancing, shared host resource arbitration, durable task leases, HA and validated personal learning and optional peer knowledge exchange. Extends MDI; preserves tier permissions. Proposed, not implemented.

Three independently deployable role profiles with progressive candidate selection. Research snapshot 2026-12-16.

| Role | Profile | Initial candidate | Alternative |
|---|---|---|---|
| Python developer | [PYTHON-DEVELOPER.md](PYTHON-DEVELOPER.md) | Qwen Python Distill 1.5B | TinyCode 164M / WizardCoder 7B |
| C developer | [C-DEVELOPER.md](C-DEVELOPER.md) | Qwen3 C-Coder 4B | Ritchie 0.1B / MISRA-C for compliance |
| Technical lead | [TEAM-LEAD.md](TEAM-LEAD.md) | Qwen3.5-4B | Nemotron Bolt E4B / FunctionGemma router |

```mermaid
flowchart TD
 U[Goal] --> T[Advisor technical lead]
 T --> P[Python developer]
 T --> C[C developer]
 P --> V[Independent tests]
 C --> V
 V --> T
 T --> R[Accepted result or escalation]
```

Resource estimate for initial team: ~6 GB Q4 weights only (2.5 + 2.5 + 1 GB); simultaneous residency on 8 GB VRAM is not guaranteed. Each worker may run on a different host. Levels indicate proposed deployment/complexity tiers, not demonstrated job seniority. Select by measured acceptance, cost and latency, not size alone. No models have been locally benchmarked in this study. Model links and claims are carried forward from prior research and require verification before deployment. See [original catalog](../NARROWLY-SPECIALIZED-AI-MODELS.md). Existing AGI tier permissions remain unchanged.

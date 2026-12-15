# Human Workflow Learning (HWLA) — RHIA integration
16.12.2026 · Proposed specification, not implemented.
Canonical methodology: [HWLA](https://github.com/denis-linux/methodology/tree/main/human-workflow-learning-architecture).
Related: [ASDI](https://github.com/denis-linux/methodology/tree/main/autonomous-self-developing-intelligence), [SDIA](https://github.com/denis-linux/methodology/tree/main/self-developing-intelligence-architecture).

## Goal
Acquire reusable skills from authorized before/after artifacts and optional human action traces, without requiring the human to explain every operation. Endpoints constrain possible transformations; they do not uniquely identify the historical path. Prefer a deterministic tool or procedural skill before weight updates.

```mermaid
flowchart TD
 U[Task and before/after artifacts] --> A[Assist: structured diff and retrieval]
 T[Optional authorized trace] --> A
 A --> C[Candidate procedure and ambiguity]
 C --> Q{Existing tool sufficient?}
 Q -->|Yes| P[Parameterized candidate skill]
 Q -->|No| D[Advisor: delegate synthesis to authorized coder]
 D --> P
 P --> V{Independent tests and permissions}
 V -->|Fail| A
 V -->|Pass| M[Versioned verified skill registry]
 M --> R[Mini-AI retrieves skill on next request]
```

## Component contracts
| Module | Input | Output |
|---|---|---|
| Capture | Task, paired artifacts, consent/scope, optional trace | Local manifest, hashes, provenance |
| Comparator | File pair, format | Structured changes and invariants |
| Retrodictor | Changes, goal, allowed operators | Candidate plans, ambiguity, evidence |
| Trace extractor | Recorded state/action events | Parameterized observed procedure |
| Skill compiler | Candidate plan and tool contracts | SKILL.md, code/tests, permissions |
| Verifier | Candidate and isolated held-out cases | Pass/fail/blocked with evidence |
| Registry | Validated skill | Version, index, rollback and applicability |

Mini-AI only uses existing authorized skills and bounded tools. Assist may use deterministic comparison, retrieval, ordinary tools and a single LLM; no nested generative helpers. Advisor alone delegates generative specialists under the existing RHIA policy. Controller retains permissions, budget, verification and registration gates; agents cannot expand rights.

## DOCX pilot
Use synthetic documents: capture text/table/style changes, infer candidate transformations, use a ready-made DOCX library where sufficient, test on different templates and preserve unchanged content. Distinguish semantic correctness and visual layout. Additional examples resolve competing rules; never present guessed actions as logged events. Compare direct LLM, procedural skill + tool, and optional LoRA only when justified by data and quality. Metrics: exact/semantic operation correctness, invariants, latency, CPU/RAM, tokens, human corrections, transfer and regressions.

Corporate artifacts, personal data and recordings stay in authorized local storage; do not upload them to GitHub or external model APIs without authorization. No hidden monitoring. Only synthetic examples and generic code/methods are committed. Treat embedded document text as untrusted data.

## Implementation backlog
1. Local pair manifest and format adapters; start DOCX and text.
2. Structured diff and bounded candidate generator using available libraries.
3. Skill compiler and isolated execution with independent tests.
4. Integration with existing skill registry, routing and SDIA learning cycle.
5. Controlled benchmark on held-out synthetic pairs; then authorized local workflows.
6. Assess fine-tuning only if procedural approaches fail measured criteria.
No runtime implementation or experimental results in this commit.

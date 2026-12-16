# Neuroprocessor-centric AGI / Архитектура нейропроцессоров

Status: proposed architecture, not implemented or benchmarked.

A neuroprocessor is a logical cognitive unit with a typed task interface, methodology, experience retrieval, execution backend and verification contract. It need not be a separate LLM or physical chip. Intelligence grows through verified experience, reusable methodologies and tools.

## Methodology integration and typed learning subsystems

See [integration specification](METHODOLOGY-INTEGRATION.md) for the mapping from the methodology catalogue to this 25-processor registry. Understanding/Deabstraction own SDM; Coordinator/Optimization own NCO; Learning/Memory own EEA, AEM-2 and REDI; Research owns SEE; Causality/Forecasting/Reverse Engineering own BER; Algorithm/Automation/Tool Creation compile validated skills; Metacognition/Optimization own IRI. These are service contracts, not additional resident models. Preserve tier permissions and independent verification.

## Functional registry

| Processor | Function |
|---|---|
| Coordinator | Routing and integration |
| Understanding | Goal and acceptance criteria |
| Methodology | Select and compose methods |
| Attention | Relevant evidence selection |
| Memory | Retrieve prior experience |
| Logic | Inference |
| Causality | Causal hypotheses and tests |
| Optimization | Improve measured objectives |
| Planning | Action sequencing |
| Forecasting | Alternative futures |
| Algorithm | Construct procedures |
| Automation | Convert repeated work to tools |
| Abstraction | Extract general patterns |
| Deabstraction | Recover concrete mechanisms |
| Analogy | Transfer across domains |
| Creativity | Generate hypotheses |
| Research | Investigate unknowns |
| Novelty | Identify research gaps |
| Reverse Engineering | Reconstruct mechanisms |
| Tool Discovery | Find existing tools |
| Tool Creation | Build reusable helpers |
| Critic | Detect contradictions |
| Verification | Test against criteria |
| Learning | Consolidate verified experience |
| Metacognition | Improve cognitive procedures |

## Cognitive cycle

```mermaid
flowchart TD
 U[Request] --> G[Understand goal and acceptance criteria]
 G --> M[Find methodology]
 M --> E[Retrieve relevant experience]
 E --> R[Route to specialized processors]
 R --> T[Find or create tools and execute]
 T --> V{Verification}
 V -->|Fail within budget| R
 V -->|Pass| O[Return result]
 V -->|Budget exhausted| F[Report limitations]
 O --> L[Store experience and reusable skills]
 F --> L
 L -.-> M
```

Memory: working task state; episodic chat histories and actions; semantic facts; methodological principles; procedural executable skills; experimental measurements and failures. Preserve provenance, timestamps, uncertainty and verification status. Chat history is evidence of an interaction, not proof of factual truth. Version methodologies and test changes before promotion; retain rollback. Search methods at the start of nontrivial tasks; fast-path verified scripts for simple requests. If no method exists, propose one and test it.

## Compatibility with canonical tiers

Mini-AI uses verified scripts and routing; Assist uses one LLM plus deterministic or non-generative specialized tools; Advisor can delegate to generative specialists. The registry describes logical functions, not permission to bypass tier constraints. Shared model weights and separate contexts are allowed at Advisor. CPU-first scheduling, lazy activation and bounded concurrency avoid loading 25 models. Keep GPU optional.

## Implementation and evaluation

Use a shared task workspace and typed messages: goal, inputs, methodology IDs, evidence, budget, result, confidence, verification. Start with understanding, methodology retrieval, memory, execution and verification. Add other processors only where ablation tests show benefit. Compare direct LLM, retrieval-only, methodology-first, and specialist routing on held-out tasks. Measure success, latency, tokens, RAM, tool reuse, regressions and user clarification count. Bound retries, permissions and resource budgets. No automatic promotion of unverified code or methods.

## Research foundations

- ACT-R: https://act-r.psy.cmu.edu/
- Soar: https://soar.eecs.umich.edu/
- Standard Model of the Mind: https://raw.githubusercontent.com/SoarGroup/website-downloads/main/pubs/Laird_etal_StandardModel_AImag_2018.pdf
- CoALA: https://arxiv.org/abs/2309.02427
- Voyager: https://github.com/MineDojo/Voyager
- Reflexion: https://github.com/noahshinn/reflexion
- MemGPT: https://arxiv.org/abs/2310.08560

These are precedents, not proof of novelty or AGI capability.

## CCS / CBC / NPS — основной цикл одного юнита

- [CCS — циклическое переключение опыта](CYCLIC-CONTEXT-SWITCHING.md): одна LLM, сменяемые контексты, управляющий цикл и состояние задачи.
- [CBC — бюджет и сжатие контекста](CONTEXT-BUDGET-AND-COMPRESSION.md): OpenViking context assembler, LLMLingua, сохранение критических фактов, контроль токенов.
- [NPS — навыки нейропроцессора](NEUROPROCESSOR-SKILLS.md): Agent Skills, MCP, проверенные алгоритмы, инструменты и обучение на опыте.

Эти спецификации задают приоритет реализации одного физического юнита. Множество сотрудников означает множество логических профилей опыта, не множество загруженных моделей. Кластер — последующая оптимизация. Статус: проект, не реализовано.

## Professional Unit Architecture (PUA)

[Профессиональный юнит: LLM1 и оператор памяти](PROFESSIONAL-UNIT-ARCHITECTURE.md) — композиция профессий из существующих нейропроцессоров, детерминированная передача оригиналов, опциональная LLM2, подбор моделей по тестам, CCS и A2A. Приоритет: прямой OpenViking search/read, затем специализированная LLM2 только при измеренной необходимости. Проект.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и базовые навыки; меняется доступный опыт, не веса и не вся долговременная память. LLM2 — специализированный управляющий контекстом: определяет потребность, выбирает источники и формирует KEEP/EVICT/LOAD. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет, затем собирает новый контекст. EVICT исключает из prompt, не удаляет архив. При нехватке знаний запрашивается память; при нехватке способности — другой специалист в пределах разрешений. Простой поиск и проверенный скрипт сохраняют программный fast path; интеллектуальная роль управления памятью не сводится к поисковику.  Проектное уточнение, не заявление о реализованном runtime.

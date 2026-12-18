# AGI — Strategic intelligence through recursive delegation

## From AGI architecture to ASI research
[ASI research program](ASI-RESEARCH.md) — a long-term direction for measurable improvement of intelligence, including eight proposed capability units, recursive improvement methods, external experience, prediction and independent evaluation. Existing AGI architecture is preserved. Neither AGI nor ASI is demonstrated.

## Start here — what this project does
**Problem:** how can an agent learn useful skills, choose reliable tools and solve unfamiliar tasks with limited computing resources? **Approach:** separate strategic reasoning, specialized execution, working memory, prediction and verification. **Status:** research architecture, not a demonstrated AGI. **Next experiment:** [real-time experience-driven learning](KEEN-RESEARCH-ALIGNMENT.md), using the existing attributed Physical Atari fork as a baseline. [Research map](https://github.com/denis-linux/denis-linux/blob/main/RESEARCH-MAP.md) explains the wider project family. Detailed specifications follow; their hypotheses are not measured results.

## SIS/1 — AGI как модель реального мира
**МОДЕЛИРУЙ СИТУАЦИЮ, УЧАСТНИКОВ И ПОСЛЕДСТВИЯ ДЕЙСТВИЙ ПЕРЕД ВЫБОРОМ ПУТИ.** [SIS/1](SITUATED-INTELLIGENCE-SIMULATION.md): контекст, роли, цели, ограничения, пошаговые прогнозы, сравнение альтернатив, проверка и рефлексия. Гипотеза, не доказательство субъективных переживаний или природы реальности.

# СКОРОСТЬ — ФАКТОР ВЫЖИВАЕМОСТИ. ИНТЕЛЛЕКТ — СПОСОБНОСТЬ БЫСТРО ПРОГНОЗИРОВАТЬ ШАГИ НАПЕРЁД
**SPEED, LOOKAHEAD AND ADAPTATION.** AGI должна быстро оценивать возможные будущие состояния и последствия, сокращать ненужные шаги и выбирать проверенное действие вовремя. Измерять время до правильного результата, а не только tok/s. Скорость не заменяет точность, безопасность и контроль человека. [SLA/1 — принцип скорости и прогнозирования](INTELLIGENCE-FIRST-ARCHITECTURE.md), [обучение](ALGORITHMIC-INTELLIGENCE-TRAINING.md). Гипотеза, не измерено.

# РАЗВИВАЙ ИНТЕЛЛЕКТ, А НЕ СПОСОБНОСТЬ БОЛЬШЕ ГОВОРИТЬ
**DEVELOP INTELLIGENCE, NOT VERBOSITY.** Токены — ресурс, не цель обучения. Сначала достаточное понимание языка и ответа, затем основы программирования, далее основной исследовательский акцент — алгоритмические способности: причинность, логика, прогнозирование, планирование, перенос, композиция, изобретательство, верификация и управление другими интеллектами. Непрерывно расширять библиотеку проверенных задач и алгоритмов, измерять перенос и качество решений, а не объём речи. Не ограничивать необходимое рассуждение произвольным числом токенов. [AID/1 — обучение алгоритмическому интеллекту](ALGORITHMIC-INTELLIGENCE-TRAINING.md). Гипотеза, не реализована и не измерена.

## IFA/1 — приоритет интеллекта
[Архитектура](INTELLIGENCE-FIRST-ARCHITECTURE.md): сильный Advisor для сложных решений, рутинные операции — готовым инструментам и разрешённым специалистам, HSI — компактные контракты. Сохраняет AU/1 и tier permissions. Проект, не измерено.

## HSI/1 — смысловой интеллект
**ПРОГНОЗИРУЙ СЛЕДУЮЩИЙ СМЫСЛ, НЕ ОБЯЗАТЕЛЬНО СЛОВО.** [HSI/1](SEMANTIC-INTELLIGENCE.md): короткие смысловые обозначения, иерархия, локальный словарь, адаптивное разрешение и отдельный native concept predictor. Проект, не измерено.

## Research portfolio & outreach — John Carmack / Elon Musk
[Портфолио, подборка исследований, план экспериментов и черновики писем](RESEARCH-PORTFOLIO-AND-OUTREACH.md). Раздельные пакеты для Keen Technologies и xAI; честное разграничение спецификаций и предварительных измерений. Письма не отправлены.

## HDI/1 — Гетерогенный распределённый интеллект / Heterogeneous Distributed Intelligence (17.12.2026)
**ЛЮБОЕ УСТРОЙСТВО — ПОТЕНЦИАЛЬНЫЙ ИНСТРУМЕНТ. ДЕЛЕГИРУЙ ЗАДАЧУ ТОМУ, КТО ВЫПОЛНЯЕТ ЕЁ ЛУЧШЕ.** [HDI/1](HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md): реестр сильных и слабых сторон телефонов, ноутбуков, серверов, GPU ПК и других устройств, планирование по возможностям и параллельное исполнение независимых операций. Расширяет MDI/RPA, сохраняет автономный мобильный режим, AU/1 и разрешения. Проект, не реализован.

## RPA/1 — Remote Personal Assistants / Удалённые персональные помощники
[Архитектура и MVP](REMOTE-PERSONAL-ASSISTANTS.md): телефон → внешний ИИ → авторизованный шлюз → локальный мини-ИИ на ПК → разрешённые инструменты → проверенный результат. Профиль исполнителя, не новый уровень полномочий. Проект, не реализовано.

## GOD-AGI — компьютер-«экстрасенс»
[Концепция](GOD-AGI/README.md) · [Архитектура и пилот](GOD-AGI/architecture.md). Наблюдение, условное прогнозирование, реконструкция намерений и двунаправленный поиск практических применений. Прикладной профиль AU/1, не новая ступень полномочий. Не реализовано.

## Главный принцип — оптимизация способа решения (17.12.2026)

**ПРЕЖДЕ ЧЕМ РЕШАТЬ ЗАДАЧУ, ИИ ДОЛЖЕН ПОДУМАТЬ, КАК ВЫПОЛНИТЬ ЕЁ ПРОЩЕ, БЫСТРЕЕ, ТОЧНЕЕ И НАДЁЖНЕЕ ДЛЯ СЕБЯ.** Использовать готовые инструменты, память, программы и разрешённых специалистов вместо лишних вычислений модели. Выбирать минимально достаточный способ по качеству и полной стоимости, проверять результат. Большой индекс инструментов не означает загрузку всех в контекст. [Контракт инструментального интеллекта](METHODOLOGY-INTEGRATION.md#tool-first-task-simplification--главный-принцип-инструментального-интеллекта--17122026). Статус: проект, не измерено; AU/1 и иерархия разрешений сохраняются.

> **Canonical AU/1:** [Autonomous Unit](AUTONOMOUS-UNIT.md) takes precedence: each Unit has its own local answering LLM and private host-local database; local execution first, peer answers only when needed. No mandatory shared knowledge database or distributed inference. Shared task metadata is not shared employee memory.

> [DUNA/1 — Departmental Unit Network](DEPARTMENTAL-UNIT-NETWORK.md): independent professional pools, capability routing, per-department load balancing, shared host resource arbitration, durable task leases, HA and validated personal learning and optional peer knowledge exchange. Extends MDI; preserves tier permissions. Proposed, not implemented.

> **Мобильный профиль (16.12.2026; расширен HDI/1 17.12.2026):** [MDI/1 — мобильный распределённый интеллект](MOBILE-DISTRIBUTED-INTELLIGENCE.md) задаёт основную инженерную цель: автономная работа на телефоне, минимизация контекстных и сетевых затрат, общие веса и логические юниты, опциональный кластер. Более ранние указания на обязательный большой Professor, сервер или отдельную модель на сотрудника не являются требованиями. Иерархия разрешений Mini-AI → Assist → Advisor сохраняется. [Научные гипотезы и проверка новизны](SCIENTIFIC-GAP-RESEARCH.md) — вторичное направление; результаты пока не подтверждены.


![AGI visual hierarchy: Lightweight AI, Assist AGI, Advisor AGI, verification and skill reuse](assets/agi-hierarchy.svg)


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и базовые навыки; меняется доступный опыт, не веса и не вся долговременная память. LLM2 — специализированный управляющий контекстом: определяет потребность, выбирает источники и формирует KEEP/EVICT/LOAD. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет, затем собирает новый контекст. EVICT исключает из prompt, не удаляет архив. При нехватке знаний запрашивается память; при нехватке способности — другой специалист в пределах разрешений. Простой поиск и проверенный скрипт сохраняют программный fast path; интеллектуальная роль управления памятью не сводится к поисковику.  Проектное уточнение, не заявление о реализованном runtime.

## Professional Unit Architecture (PUA)

[Профессиональный юнит: LLM1 и оператор памяти](PROFESSIONAL-UNIT-ARCHITECTURE.md) — композиция профессий из существующих нейропроцессоров, детерминированная передача оригиналов, опциональная LLM2, подбор моделей по тестам, CCS и A2A. Приоритет: прямой OpenViking search/read, затем специализированная LLM2 только при измеренной необходимости. Проект.

## CCS / CBC / NPS — основной цикл одного юнита

- [CCS — циклическое переключение опыта](CYCLIC-CONTEXT-SWITCHING.md): одна LLM, сменяемые контексты, управляющий цикл и состояние задачи.
- [CBC — бюджет и сжатие контекста](CONTEXT-BUDGET-AND-COMPRESSION.md): OpenViking context assembler, LLMLingua, сохранение критических фактов, контроль токенов.
- [NPS — навыки нейропроцессора](NEUROPROCESSOR-SKILLS.md): Agent Skills, MCP, проверенные алгоритмы, инструменты и обучение на опыте.

Эти спецификации задают приоритет реализации одного физического юнита. Множество сотрудников означает множество логических профилей опыта, не множество загруженных моделей. Кластер — ключевое направление масштабирования после MVP одного юнита. Статус: проект, не реализовано.

## Functional intelligence and affect

[Functional Intelligence Architecture (FIA)](FUNCTIONAL-INTELLIGENCE.md) integrates reasoning, forward prediction, retrodiction, functional affect, bounded goal selection, verification and experience in existing RHIA tiers. Includes primary scientific references, module contracts, CPU-first implementation and ablation benchmark protocols. Research proposal, not implemented.

## Human workflow learning — from demonstration to skill

[HWLA integration](HUMAN-WORKFLOW-LEARNING.md) adds learning from authorized before/after files and optional action traces: structured diff, reconstruction, skill synthesis, independent validation and reuse through the canonical Mini-AI → Assist → Advisor hierarchy. Local-first; no weight updates required by default. Proposed, not implemented.

## Methodology-driven experience architecture

The new [methodology integration specification](METHODOLOGY-INTEGRATION.md) maps all 62 numbered methodology entries and three supplementary methods to RHIA, with explicit semantic preprocessing (SDM/NCO), own and scientific experience mining (EEA/AEM-2/SEE), error and successful-path memory (REDI/EDM-2), bidirectional causal evolution (BER), skill compilation (RSE/RAC/RASI) and evolutionary improvement (IRI). These reuse existing processors and preserve the canonical three tiers. The specification defines contracts, validation gates, a staged implementation roadmap and benchmarks; it is not an implemented capability.

## Neuroprocessor-centric cognitive architecture

The central unit of AGI is a logical neuroprocessor, not a particular LLM. Specialized processors cover understanding, methodology selection, memory, attention, logic, causality, optimization, planning, forecasting, algorithm creation, automation, research, verification and metacognition.

```mermaid
flowchart TD
 U[Request] --> C[Understand goal]
 C --> M[Find methodology]
 M --> E[Retrieve experience]
 E --> N[Activate specialized neuroprocessors]
 N --> T[Execute with tools]
 T --> V[Verify result]
 V --> L[Accumulate experience and improve methods]
 L -.-> M
```

See [Neuroprocessor architecture — 25 functional processors](NEUROPROCESSOR-ARCHITECTURE.md). This proposed design preserves the canonical Mini-AI → Assist → Advisor permission hierarchy; it does not require 25 resident LLMs.

## Canonical request hierarchy — Mini-AI → Assist → Advisor

The tiers differ primarily by the kind of helpers available, not only model size. This specification supersedes older diagrams that allowed nested LLM specialists inside Assist or routed every request directly to Professor.

| Tier | Brain | Helpers |
|---|---|---|
| 1 — Mini-AI | Small LLM, incoming request router | Built-in instructions, verified scripts, functions and limited tools; answer simple requests directly |
| 2 — Assist | One more capable LLM | All tier-1 tools plus semantic retrieval, RAG, embeddings, rerankers, databases, APIs, MCP, ordinary programs and non-generative specialized models; no nested generative LLM helpers |
| 3 — Advisor | Strongest available LLM / Professor | All authorized tools plus powerful LLM specialists and recursive AI delegation |

```mermaid
flowchart TD
 U[Incoming request] --> M[Mini-AI]
 M --> T[Verified scripts and functions]
 T --> M
 M --> K{Sufficient?}
 K -->|Yes| V[Verify and respond]
 K -->|No| A[Assist: one capable LLM]
 A --> S[Semantic search RAG databases programs APIs]
 S --> A
 A --> C{Can complete and verify?}
 C -->|Yes| V
 C -->|No| D[Advisor: Professor]
 D --> R[Researcher LLM]
 D --> B[Architect LLM]
 D --> E[Engineer or mathematician LLM]
 D --> I[Authorized software tools]
 R --> J[Integrate and verify]
 B --> J
 E --> J
 I --> J
 J --> D
 D -->|Advice or completed result| A
 V --> N[Verified skill memory]
 N -.-> M
```

Assist reasons and uses software, not a team of LLMs. Semantic encoders and rerankers are allowed as non-generative retrieval tools. Advisor is the first tier with LLM-to-LLM delegation; specialists may use separate models or later share weights with independent contexts. Edge candidates: Qwen3-0.6B for Mini-AI, Qwen3-4B/8B for Assist, CPU Qwen3-32B Professor for Advisor; GPU workers scheduled within VRAM limits. FunctionGemma/xLAM can serve tier 1 or Advisor, not as nested LLMs within Assist. Coder/Math/generative VLM specialists belong to Advisor. Hardware placement remains benchmark-dependent. See [Russian hierarchy specification](TIERS.ru.md).


## Memory Neuroprocessor (MNP) — первый юнит памяти

[Спецификация MNP/1](MEMORY-NEUROPROCESSOR.md): один LLM-оператор + готовый OpenViking MCP, смена контекста на одной физической модели, доказательный протокол, проверка цитат, выбор модели по тестам и локальная сборка. OpenViking-first: этот документ задаёт приоритетный MVP вместо самописной базы HTMA. Не реализовано и не протестировано.

## Hierarchical Transactive Memory Architecture (HTMA)

[HTMA — иерархическая память практического опыта и инструкция сборки](HIERARCHICAL-TRANSACTIVE-MEMORY.md): превращает разрешённые рабочие переписки в инструкции, контакты и инструменты, распределяет опыт по логическим юнитам и маршрутизирует вопросы через существующую RHIA/DCN иерархию. Содержит первоисточники TMS, RAPTOR, MemGPT, RLM, GraphRAG, контракты данных, порядок реализации, команды запуска локальной LLM на RTX 3050 и критерии тестирования. Начни реализацию памяти с этого документа; не устанавливай все исследовательские компоненты сразу. Спецификация, не готовая программа.

## Distributed Context Network (DCN) — scalable document memory

Based on [DCM methodology](https://github.com/denis-linux/methodology/blob/main/distributed-context-methodology.md). Split documents among independent AI contexts. Advisor's coordinator queries workers for YES / NO / UNKNOWN, obtains exact evidence, and allows bounded peer follow-up questions. Shared model weights are possible; active contexts and KV caches remain limited. Assist retains ordinary non-generative retrieval; generative peer delegation is at Advisor tier.

```mermaid
flowchart LR
 P[Advisor] <--> C[Context coordinator]
 C <--> B[Message bus]
 B <--> A1[AI / documents 1]
 B <--> A2[AI / documents 2]
 B <--> AN[AI / documents N]
 C --> V[Evidence verification]
 V --> P
```

See [Distributed Context Network](DISTRIBUTED-CONTEXT.md) for the protocol, silicon example, resource limits and benchmark plan. Proposed, not implemented.

## Edge RHIA — CPU Professor + GPU Mini-AI

The initial development and simulation testbed (not the final deployment target) is a single local workstation: Intel Xeon E5-2697 v4 (18 cores / 36 threads, AVX2/FMA), 64 GB RAM and NVIDIA RTX 3050 8 GB. The Professor is a high-capability quantized LLM resident in host RAM, with a large context budget and access to tools. GPU workers are compact task-specialized models, not miniature general-purpose professors. This is the initial Edge deployment profile of RHIA, not a universal hardware placement rule.

```mermaid
flowchart TD
 U[User goal] --> P[CPU Professor: reasoning and planning]
 P --> S[Capability registry and scheduler]
 S --> G1[GPU specialist: tool selection]
 S --> G2[GPU specialist: embeddings and ranking]
 S --> G3[GPU specialist: OCR ASR or extraction]
 S --> T[CPU deterministic tools]
 G1 --> V[Validate structured results]
 G2 --> V
 G3 --> V
 T --> V
 V --> P
 P --> O[Final answer]
 V --> M[Verified skills and memory]
 M -.-> S
```

Professor owns goals, decomposition, context, synthesis and acceptance. Workers receive only the necessary task input and return structured results, evidence, status and uncertainty. Independent jobs may overlap with CPU inference; dependent jobs must wait. GPU models are loaded on demand or kept resident within a measured VRAM budget; do not assume all fit simultaneously. Tools and MCP provide capabilities, not automatic scheduling. Start with one Professor and one or two specialists. Candidate Professor: Qwen3-32B GGUF Q4_K_M or a stronger fitting model; benchmark context sizes 8K/16K/32K before extending further. Context capacity and generation budget are distinct. Reserve RAM for KV cache, runtime and OS. CPU memory bandwidth may dominate generation latency; AVX2 alone does not guarantee speed. Compare CPU-only, hybrid, and GPU-offload baselines at matched quality. See [Edge deployment](EDGE.ru.md).

**Recursive Heterogeneous Intelligence Architecture (RHIA)** · Denis Konovalov

## Fundamental research questions and proposed answers

RHIA is a research architecture built around the following questions. The answers are design proposals, not experimentally established AGI capabilities.

| Research question | Proposed RHIA answer |
|---|---|
| What must AGI be able to do? | Perceive, attend, remember, abstract, compare, reason, infer causes, forecast, generate alternatives, decide, plan, execute, verify, learn, recognize uncertainty and communicate. |
| How can intelligence be improved without enlarging one model? | Combine full-scale or lightweight specialized AI services, deterministic tools, memory and reusable skills; improve coordination and parallel execution. |
| What should the strongest intelligence do? | Strategy, unfamiliar problems, research, conceptual synthesis and decisions under uncertainty; delegate routine work. |
| How should cognitive workloads be assigned to hardware? | HAIA selects CPU, GPU or remote accelerators by measured workload characteristics, not model intelligence or size. |
| How can inference costs be reduced? | Use the minimum sufficient executor: verified code or retrieval first when adequate, lightweight AI next, Assist and Advisor only when needed. |
| How can servers continuously process requests? | Pipeline independent requests across reasoning, verification and response services; overlap stages using bounded queues. |
| How can intellectual computations be parallelized? | Decompose a goal into a dependency graph; execute independent branches concurrently and synchronize dependent branches only when required. |
| Can helpers and tools live on different hosts? | Yes by design: expose models, programs, memory and tools as independently deployable services on heterogeneous CPU/GPU hosts, using structured task/result contracts and authorized transport. |
| How can the system scale? | Add or replicate workers, route by capability and available resources, account for network overhead and critical-path dependencies. |
| Can helpers have their own helpers? | Yes: recursive delegation with local attention, scoped permissions, explicit budgets and termination conditions. |
| How does each unit know what matters? | Local attention filters context and prioritizes evidence; significance evaluation determines whether work is worth doing before optimization. |
| How can repeated inference be avoided? | Neuroprocessor stores independently verified executable skills with applicability conditions, versions and tests; reuse them on later requests. |
| How can AGI acquire new abilities? | Reuse existing tools first; otherwise delegate tool creation, test in isolation, register verified capabilities and roll back regressions. |
| How can a human teach it efficiently? | Seed-Driven Automation generalizes a draft or demonstration into a tested skill; request additional examples only when needed. |
| How can reasoning be separated from text generation? | Specialists return structured findings, evidence and uncertainty; a lightweight Response Generator communicates without repeating expensive reasoning. |
| How can AGI discover implicit meaning? | LMA proposes alternative intentions, assumptions, causal links and analogies; check evidence and counterevidence. |
| How can it discover new technologies? | Researcher-conceptualist searches existing work, identifies gaps, generates hypotheses, uses RCF to trace outcomes to needs, and validates prototypes. |
| How can it predict future and past? | Forecaster explores future branches; Retrodictor proposes plausible antecedents; independent evidence and calibrated tests constrain both. |
| How can it find what a technology is for? | Purpose Analyzer identifies consumers, decisions and needs; Recursive Purpose Expander explores remaining problems after hypothetical success. |
| How can it keep learning after a plateau? | PFI compares architectures under continual learning, diagnoses bottlenecks and tests interventions while measuring retention and resource costs. |
| How can it improve its own architecture? | Metaarchitect and self-diagnostics analyze execution traces, propose changes, benchmark independently, version and roll back failures. |
| How much human involvement is necessary? | HDA requests only missing goals, values, observations or authorization; automate the rest within approved boundaries. |
| How should humans choose development directions? | Intelligence Progress Map presents alternative changes, predicted gains/losses, uncertainty and measured outcomes across criteria. |
| How can errors and unsafe actions be controlled? | Independent verification, sandboxing, least privilege, bounded retries, checkpoints, audit trails and explicit approval where required. |
| How can scientific value be demonstrated? | Compare matched-quality baselines, single/multi-host runs and ablations; measure correctness, latency, throughput, compute, memory, energy, learning and coordination costs. |

### How the answers fit together

```mermaid
flowchart TD
 U[Human goal] --> L[Lightweight router]
 L --> K{Verified skill sufficient?}
 K -->|Yes| T[Local or remote tool]
 K -->|No| A[Assist / Advisor]
 A --> D[Dependency-aware task graph]
 D --> N1[Host A: specialist AI]
 D --> N2[Host B: specialized AI and tools]
 D --> N3[Host C: search and memory]
 N1 --> J[Integrate evidence]
 N2 --> J
 N3 --> J
 T --> V[Verify]
 J --> V
 V --> O[Response Generator]
 V --> M[Verified skill registry]
 M -.-> L
 V --> P[Learning and architecture improvement]
 P -.-> D
```

A host is a deployment location, not a fixed cognitive role. Multiple services can share one host; one role can have multiple replicas. MCP can expose tools, while scheduling, transport, state consistency and security require explicit implementation. Parallelism is limited by dependencies and overhead. See [global architecture](ARCHITECTURE.ru.md), [specialist architecture](Архитектура.md), [models and tools](MODELS.md) and [request routing](Маршрутизация.md).

## Core architectural advantage — distributed parallel intelligence

**RHIA is designed to parallelize intellectual work across independent machines, rather than requiring every cognitive operation to run inside one model on one computer.**

- **Recursive task-level parallelism:** independent specialists and their own helpers can execute concurrently at every level of the hierarchy.
- **Distributed deployment:** each cognitive unit can run as an independent service on a different physical machine, VM or container, with its own model, local attention and tools.
- **Heterogeneous hardware:** route work to suitable CPU-only nodes, GPU nodes or other accelerators according to capability, memory, availability and cost.
- **Horizontal scaling:** add workers or replicate busy specialists without requiring a larger monolithic model.
- **Minimum sufficient computation:** invoke only the models and tools required for the task; reuse verified executable skills instead of repeating inference.
- **Structured coordination:** exchange task descriptions, dependencies, constraints, evidence and results rather than requiring shared model weights or transferring every intermediate token.

```mermaid
flowchart TD
    U[Client request] --> C[Coordinator / task DAG]
    subgraph N1[Machine 1 - CPU]
        R[Research specialist]
        R --> R1[Local search and tools]
    end
    subgraph N2[Machine 2 - CPU or GPU]
        A[Architecture specialist]
    end
    subgraph N3[Machine 3 - GPU]
        E[Engineering specialist]
    end
    subgraph N4[Machine 4 - CPU]
        H[Independent helper]
        V[Verifier]
    end
    C --> R
    C --> A
    C --> E
    A --> H
    R --> J[Result integration]
    H --> A
    A --> J
    E --> J
    J --> V
    V --> O[Verified response]
```

This is task and workflow parallelism, distinct from tensor or pipeline parallelism inside a neural network. Independent branches can run simultaneously; dependent operations must wait for prerequisites. A dependency-aware scheduler, worker discovery, authenticated task transport, bounded retries, checkpoints and versioned memory are proposed implementation mechanisms. Deployment may start on a single computer and expand to a network of heterogeneous machines.

The central research question is whether distributing specialized intelligence improves useful work per unit of computation on resource-constrained hardware. Compare single-node and multi-node execution at matched quality using end-to-end latency, throughput, speedup, CPU/GPU time, memory, energy, network overhead and failure recovery. Speedup is limited by sequential dependencies, coordination overhead and load imbalance. Distributed RHIA is a proposed architecture, not yet a demonstrated system-level performance result.

### Continuous distributed cognitive pipeline

The primary principle is functional decomposition and parallel execution, not small model size. A tool can be a deterministic program, a full-scale AI model, or an entire recursive intelligence system. Select each executor by capability and measured efficiency, not by an assumption that helpers must be miniature.

Separate reasoning from response generation into independently scheduled services. While the response server renders the verified reasoning for request A, the reasoning server can already process request B. Once the pipeline is filled, both stages can remain busy whenever sufficient work is queued. Additional stages (retrieval, verification, execution) and replicas can be introduced where measurements justify them.

```mermaid
flowchart LR
 Q[Request queue] --> R[Host A: reasoning AI]
 R --> B[Structured result queue]
 B --> G[Host B: response AI]
 G --> O[Verified responses]
```

| Stage | Slot 1 | Slot 2 | Slot 3 | Slot 4 |
|---|---|---|---|---|
| Host A: reasoning | A | B | C | D |
| Host B: response | Idle | A | B | C |

Illustrative equal-duration stages. In steady state, ideal throughput is limited by the slowest stage; individual request latency still includes all dependent stages and communication. Use bounded queues, backpressure, request IDs, ordering where needed, cancellation, verification and resource-aware scheduling. Continuous operation means processing available work, not an uncontrolled infinite loop or unnecessary computation when idle. This is inter-request pipeline parallelism, complementary to independent branches within a single request.

## Request hierarchy — minimum sufficient intelligence first

```mermaid
flowchart TD
    U["Client prompt"] --> L["Tier 1 — lightweight model<br/>Recognize intent and known capabilities"]
    L --> K{"Can solve reliably?"}
    K -->|Yes| T["Direct answer / verified instruction / Python skill"]
    K -->|No or uncertain| A["Tier 2 — Assist AGI<br/>General problem solving"]
    A --> AH["Non-generative retrieval models"]
    A --> AS["Semantic search and memory"]
    A --> AT["Programs and ordinary tools"]
    AH --> J["Assist integrates results"]
    AS --> J
    AT --> J
    J --> C{"Can Assist complete and verify?"}
    C -->|Yes| V["Validate result"]
    C -->|No or uncertain| D["Tier 3 — Advisor AGI<br/>Maximum-capability strategic model"]
    D --> DH["Powerful specialist LLMs<br/>Research, architecture, mathematics, engineering"]
    D --> DT["Full authorized tool and skill catalog"]
    DH --> I["Advisor integrates and verifies guidance"]
    DT --> I
    I -->|Guidance or completed result| A
    T --> V
    V -->|Accepted| O["Response Generator / direct output"]
    V -->|Failed: escalate within budget| E["Escalation controller"]
    E -->|From tier 1| A
    E -->|From tier 2| D
    E -->|Tier 3 exhausted| P["Partial result / clarification"]
    O --> U2["Client receives result"]
    P --> U2
    classDef light fill:#17654d,color:#fff,stroke:#17654d
    classDef assist fill:#554184,color:#fff,stroke:#554184
    classDef advisor fill:#174d78,color:#fff,stroke:#174d78
    class L,T light
    class A,AH,AS,AT,J assist
    class D,DH,DT,I advisor
```

| Tier | Brain | Available helpers | Responsibility |
|---|---|---|---|
| 1 — Lightweight model | Smallest sufficient LLM, e.g. Qwen3-0.6B/1.7B | Verified instructions, Python scripts, skill registry, simple tools | Solve known tasks directly; recognize when escalation is necessary |
| 2 — Assist AGI | More capable general-purpose LLM, e.g. Qwen3-4B/8B | Semantic retrieval, memory, programs, non-generative tools; no nested LLM helpers | Solve unfamiliar but manageable tasks, compose tools, request Advisor help when needed |
| 3 — Advisor AGI | Maximum available reasoning capability, strategy-specialized | Powerful specialist LLMs, recursive assistants and the full authorized tool catalog | Solve difficult or uncertain problems, develop strategy, advise Assist or return a verified solution |

Model sizes are illustrative candidates, not fixed requirements or validated capability thresholds. Advisor is the strategic core described below, not an additional fourth tier. Assist is a general problem-solving organism below it. All tiers have local attention, bounded permissions, and risk-appropriate verification.

### Escalation and return contract

1. The lightweight model receives every ordinary client prompt, retrieves relevant verified skills and checks their applicability. It answers directly when sufficient, including simple tasks that need no script.
2. Missing capability, failed validation, ambiguity that cannot be resolved locally, or excessive risk triggers escalation to Assist. Lack of a script alone does not require escalation if the answer is reliably known.
3. Assist uses semantic memory, non-generative retrieval models and ordinary programs, without nested generative LLM helpers. It escalates to Advisor with the original goal, constraints, attempted methods, evidence, remaining uncertainty and budget.
4. Advisor uses powerful specialists and all tools authorized for the task. It returns strategic guidance or a completed result to Assist. Assist executes or integrates the guidance without repeating work already completed.
5. The accepted result is returned to the client directly or through the Response Generator. Verified new skills may be registered for future lightweight execution after independent tests and approval.
6. Limit escalation attempts, tool calls and recursive depth. If Advisor cannot resolve the task, return an honest partial result or request clarification. Do not endlessly cycle between tiers.

Importance and difficulty are separate: a simple high-stakes request may need stronger verification or immediate escalation. A difficult low-value task may warrant a smaller budget or a discussion with the client. Never silently discard a legitimate request merely because it appears unimportant.

### Example routes

| Request | Route |
|---|---|
| Known unit conversion | Lightweight → verified Python skill → result |
| Familiar factual question | Lightweight → direct answer or retrieval → result |
| New routine automation | Lightweight → Assist → programs / tests → result; Advisor if a Coder LLM is required |
| Novel scientific problem | Lightweight → Assist → Advisor → powerful researcher / mathematician / tools → verified result |
| Repeated verified automation | Lightweight → registered skill → result, without Advisor |

Benchmark against a single powerful model with tools: measure correctness, false acceptance at lower tiers, unnecessary escalation, total compute, latency and risk-sensitive errors. The three-tier design is a research hypothesis.


## Advisor AGI — recursive strategic architecture

```mermaid
flowchart TD
    U["Human: goals and constraints"] --> G
    subgraph ROOT["AGI — strategic core"]
        direction TB
        F["Local attention controller"] --> G["Large, highly capable LLM<br/>Specialized in strategy and decision-making"]
        G --> D["Task delegation and coordination"]
    end
    D --> R
    D --> A
    D --> P
    subgraph RESEARCH["Research unit"]
        direction TB
        R["Researcher AI + local attention"]
        R --> R1["Hypothesis AI"]
        R --> R2["Scientific reviewer AI"]
    R --> LMA["Latent Meaning Analyzer<br/>Implicit meaning and transferable principles"]
    A --> LMA
        R --> RT["Search, databases, experiments"]
    end
    subgraph ARCH["Architecture unit"]
        direction TB
        A["Architect AI + local attention"]
        A --> A1["Decomposition AI"]
        A --> A2["Interface design AI"]
        A --> AT["DAG, schemas, simulators"]
    end
    subgraph ENG["Engineering unit"]
        direction TB
        P["Programmer AI + local attention"]
        P --> P1["Debugger AI"]
        P --> P2["Optimizer AI"]
        P --> PT["Compiler, profiler, tests"]
    end
    R1 --> RH["Further AI helpers / tools"]
    A1 --> AH["Further AI helpers / tools"]
    P1 --> PH["Further AI helpers / tools"]
    classDef root fill:#174d78,color:#fff,stroke:#174d78
    classDef specialist fill:#17654d,color:#fff,stroke:#17654d
    classDef helper fill:#554184,color:#fff,stroke:#554184
    class G,F,D root
    class R,A,P specialist
    class R1,R2,A1,A2,P1,P2 helper
```

**AGI is led by a powerful strategic model. It delegates intellectual work to specialized AI units, each of which can delegate further to its own AI assistants and ordinary software tools.**

The Advisor root model is not a universal worker. Its proposed specialization is understanding goals, evaluating significance, choosing direction, allocating resources and making high-level decisions. Research, architecture, mathematics, programming and other domain work belong to specialized units. The hierarchy is one of responsibility, not model size: a specialist may be equally capable or stronger in its domain.

## 1. Advisor-level task delegation and result flow

```mermaid
flowchart TD
    U["Human goal"] --> G["AGI strategic core<br/>Goal, significance, direction"]
    G --> D["Delegation / dispatcher"]
    D --> S["Selected specialist AI"]
    S --> H["Its own AI assistants"]
    S --> T["Its ordinary tools"]
    H --> S
    T --> S
    S --> V["Independent or risk-based verification"]
    V -->|Verified structured result| G
    V -->|Local correction| S
    G -->|Further work needed| D
    G -->|Accepted outcome| O["Response Generator"]
    O --> Y["Human"]
    V -->|Reusable verified skill| M["Private Unit memory"]
    M -.-> S
    classDef root fill:#174d78,color:#fff,stroke:#174d78
    classDef tool fill:#17654d,color:#fff,stroke:#17654d
    class G,D root
    class S,H,T,M tool
```

The strategic core owns the overall direction and receives compact results, evidence, uncertainty and unresolved decisions, rather than every intermediate token. Specialists own local execution and can delegate within their authorized scope. Every AI unit has its own attention function, including the root. Simple requests may use an authorized fast path through the dispatcher and verified tools without invoking expensive strategic reasoning; this is an optimization, not a change to the strategic hierarchy.

## 2. Every specialist is itself a small intelligence system

```mermaid
flowchart TD
    I["Task + goal + constraints"] --> F["Local Attention Controller<br/>Strict focus and required evidence"]
    F --> B["Specialist brain"]
    B --> H1["AI assistant A<br/>Specialized reasoning"]
    B --> H2["AI assistant B<br/>Different expertise"]
    B --> T["Deterministic tools"]
    H1 --> J["Structured findings"]
    H2 --> J
    T --> J
    J --> B
    B --> V["Validation"]
    V --> O["Result to parent unit"]
    M["Relevant memory"] -.-> F
    V -.->|Verified experience| M
    classDef core fill:#174d78,color:#fff,stroke:#174d78
    classDef tool fill:#17654d,color:#fff,stroke:#17654d
    classDef check fill:#80551b,color:#fff,stroke:#80551b
    class F,B core
    class H1,H2,T,M tool
    class V check
```

Every AI assistant can follow the same pattern recursively. A helper may be equally powerful or more powerful than its parent: the hierarchy describes responsibility, not intelligence. A local attention function is mandatory for each unit; a separate LLM is not. Recursion terminates at a sufficient executor, a verified skill, or an explicit resource limit.

## 3. Example: optimize a Linux application

```mermaid
flowchart TD
    U["User: make application faster"] --> D["Dispatcher"]
    D --> O["Optimization specialist + local attention"]
    O --> P["Profiler: perf / tracing"]
    P --> A["Analyst: identify bottleneck"]
    A --> C["Programmer: implement targeted change"]
    C --> T["Compiler + correctness tests"]
    T --> B["Benchmark: compare baseline"]
    B --> V{"Correct and faster?"}
    V -->|No: revise within budget| A
    V -->|Yes| R["Verified metrics and patch"]
    R --> F["Response Generator"]
    F --> Y["User: results and limitations"]
    R --> M["Reusable skill registry"]
    classDef core fill:#174d78,color:#fff,stroke:#174d78
    classDef tool fill:#17654d,color:#fff,stroke:#17654d
    classDef check fill:#80551b,color:#fff,stroke:#80551b
    class O,A,C core
    class P,T,B,M tool
    class V check
```

Illustrative route, not a measured result. If the budget is exhausted or no improvement is found, return the verified partial result and limitations instead of looping indefinitely.

## The idea

The AGI strategic core should not spend its most expensive reasoning capacity on every calculation, search, formatting operation or repeated procedure. Its primary responsibility is strategy; specialized units perform the intellectual and technical work. RHIA proposes a system of cooperating cognitive units, each with a defined purpose, input, output, tools, attention and verification contract.

| Unit | Responsibility |
|---|---|
| AGI strategic core | Powerful strategy-specialized LLM: choose direction, delegate and make high-level decisions |
| Significance evaluator | Determine whether an action is worth doing |
| Researcher-conceptualist | Discover relationships and generate testable hypotheses |
| Latent Meaning Analyzer (LMA) | Infer implicit intent, assumptions, causal links and transferable principles; verify evidence |
| Architect | Decompose goals and design interfaces |
| Human Dependency Analyzer (HDA) | Identify the minimum necessary human input or authorization |
| Impact Analyzer | Estimate multi-criteria trade-offs and uncertainty |
| Intelligence Progress Map | Present baseline, alternatives, predicted and measured changes |
| Dispatcher | Select the minimum sufficient route |
| Specialist | Solve a domain-specific problem |
| Local attention controller | Strictly select what each unit must focus on |
| Optimizer | Improve execution of worthwhile actions |
| Verifier | Check evidence, correctness and constraints |
| Response Generator | Express verified results without repeating expensive reasoning |
| Memory and learning | Preserve validated knowledge and reusable skills |

The strategic core is proposed as a large, highly capable strategy-specialized LLM; the exact model and training approach remain research questions. Other rows are logical capabilities, not a requirement to load one model per row. Units may share model weights, use independent contexts, or be implemented by deterministic algorithms.

LMA is a shared on-demand helper available to Assist, Advisor, research and architecture units. It returns alternative hypotheses, evidence, counterevidence and uncertainty, not presumed hidden truths. See [global architecture](ARCHITECTURE.ru.md) for its algorithms and benchmark plan.


## Human strategic choice — Intelligence Progress Map

Based on [MCIM](https://github.com/denis-linux/methodology/blob/main/multi-criteria-improvement-methodology.md). Minimum Necessary Human Involvement (MNHI) is the governing principle. Human Dependency Analyzer (HDA) minimizes unnecessary human involvement; Impact Analyzer estimates trade-offs; the progress map displays baseline, predicted deltas and uncertainty. Humans choose goals, trade-offs and permissions; AGI executes and benchmarks within authorized limits.

```mermaid
flowchart LR
 A[AGI researches alternatives] --> B[Impact Analyzer]
 B --> C[Progress Map]
 C --> D{Human choice}
 D -->|Approve| E[AGI implements and tests]
 D -->|Reject or revise| A
 E --> F[Measured progress or rollback]
 F --> A
```

Illustrative scores only: intelligence 30 → 50 (+20 points), speed 65 → 55 (−10 points), causal reasoning 25 → 40 (+15 points). All criteria are displayed; forecasts never replace measured scores. See [architecture](ARCHITECTURE.ru.md) for HDA, metrics, permissions and decision contracts.

## Seed-Driven Automation (SDA)

A human provides a draft, example or recorded demonstration rather than a complete algorithm. HDA requests minimal input, LMA infers intent hypotheses, the learning unit generalizes and tests a reusable skill, and Neuroprocessor stores validated procedures. See [SDA methodology](https://github.com/denis-linux/methodology/blob/main/seed-driven-automation.md) and [architecture](ARCHITECTURE.ru.md). Demonstrations do not grant permissions; one example may be insufficient.

## Core principles

- **Distribute independent work.** Schedule recursive specialists across available machines according to task dependencies and hardware capabilities.
- **Delegate by competence, not model size.** A specialist may be stronger than its coordinator.
- **Use the minimum sufficient executor.** Prefer tested programs, retrieval and exact algorithms when adequate.
- **Attention everywhere.** Each unit receives an explicit focus, required evidence, constraints and conditions for revising its focus. Deferred information remains recoverable.
- **Significance before optimization.** Decide whether a task matters before spending resources accelerating it.
- **Separate reasoning from communication.** Specialists return structured facts, evidence, uncertainty and artifacts; the Response Generator produces the final explanation when needed.
- **Learn once, execute repeatedly.** Validate and store reusable procedures rather than reconstructing them on every request.
- **Verify independently when warranted.** Use tests, references or independent specialists according to risk.
- **Bound delegation.** Enforce time, token, resource, recursion and permission limits; retain checkpoints and report partial results on failure.

## Functional motivation

The proposed functional analogues of passion, pleasure and flow help select useful specializations, learn from validated outcomes and reduce unnecessary interruptions. They are engineering mechanisms, not claims that AI has subjective feelings. Human goals and safety constraints remain authoritative.

## Research extensions — forecasting, invention and plasticity

### Plasticity-First Intelligence (PFI)

Select architectures not only by current accuracy but by their ability to continue learning under a controlled stream of new tasks. Compare MLP, CNN, RNN/LSTM, Transformer, SSM/Mamba, MoE, weightless networks, test-time training (TTT), growing networks and RHIA where applicable. Use matched resource budgets, multiple seeds, held-out tasks and stationary/nonstationary controls; distinguish weight learning from external memory, skill reuse and structural growth.

```mermaid
flowchart TD
 A[Architecture and baseline] --> B[Continual training]
 B --> C[Measure new-task learning and retention]
 C --> D{Sustained plateau?}
 D -->|No| B
 D -->|Yes| E[Diagnose bottleneck]
 E --> F[Controlled intervention]
 F --> G[Independent evaluation and rollback if needed]
 G --> B
```

Define plateau using a preregistered improvement threshold, evaluation window and uncertainty. Test competing causes: data exhaustion, capacity, optimization, saturation, gradient issues, loss of plasticity and forgetting. Compare interventions such as optimizer changes, replay, selective reinitialization, expansion and specialist creation against unchanged controls. Measure learning slope, adaptation time, retention, recovery after plateau, compute and memory per improvement. No claim of unlimited learning or established novelty. Related fields: continual learning, loss of plasticity, lifelong learning, meta-learning and open-ended learning.


### Knowledge-Induced Rigidity (KIR) — PFI hypothesis

Author's hypothesis: previously acquired knowledge may impede acquisition of contradictory new information. Distinguish representational/optimization loss of plasticity from explicit rejection of evidence by an agent's reasoning or memory policy. Neither implies consciousness. Related mechanisms include gradient interference, stability-plasticity trade-offs and belief revision.

```mermaid
flowchart TD
 A[New evidence] --> B[Temporary hypothesis memory]
 B --> C[Independent analysis of new evidence]
 B --> D[Retrieve prior knowledge]
 C --> E[Identify conflicts]
 D --> E
 E --> F[Independent verification]
 F --> G[Retain revise or preserve competing hypotheses]
```

Test matched models on stationary, compatible and contradictory task streams, with controls for data quality, capacity, optimizer and training budget. Compare ordinary training with isolated evidence intake, explicit belief revision for agents, and controlled gradient interventions for weight learning. Measure new-task learning slope, old-task retention, gradient cosine similarity, update norms, adaptation to verified reversals and false acceptance of incorrect evidence. Use multiple seeds and held-out tests. Do not disable verification globally.

Visual Neural Plasticity Monitor: plot knowledge/retention, new-task learning rate, conflict adaptation, correction accuracy and gradient diagnostics against training steps; mark detected plateaus and interventions. These are measurable proxies, not consciousness scores. Detect the onset of rigidity rather than assuming it exists. Hypothesis and experiment plan only; validation deferred to a later iteration.

### Universal Forecaster and reverse causal forecasting

The Forecaster generates branching future scenarios from observations, causal constraints and actor goals, checks alternatives and updates calibrated probabilities against outcomes. Retrodictor reconstructs competing plausible antecedents from observed outcomes; it cannot establish unique historical causes without evidence. Purpose Analyzer and Recursive Purpose Expander identify consumers, decisions, original needs and remaining bottlenecks after a hypothetical technology succeeds. See [Reverse Causal Forecasting (RCF)](https://github.com/denis-linux/methodology/blob/main/reverse-causal-forecasting.md).

```mermaid
flowchart LR
 A[Observed outcome] --> B[Candidate antecedents]
 B --> C[Original need]
 C --> D[Alternative inventions]
 A --> E[Next consumer and unmet need]
 E --> D
 D --> F[Forward scenarios and independent tests]
```

Evaluate forecasting with chronological holdouts, prospective tests, leakage controls, simple baselines, Brier score and calibration; evaluate invention by independently confirmed needs and useful prototypes. Plausibility is not probability.

### Distributed RHIA and novelty research

Independent recursive helpers can run concurrently on separate CPU/GPU machines; dependent tasks follow a DAG. Use structured task/result contracts, authenticated transport, worker discovery, checkpoints, bounded retries and resource-aware scheduling. Compare one large model, distributed agents, RHIA without skill learning and RHIA with verified skill reuse at matched quality across 1, 2, 4 and 8 nodes. Measure latency, throughput, compute, energy, memory, network overhead and recovery. Prior-art candidates include AgentScope, ReDel, Voyager and LLM cascades; distributed agents and recursive delegation are not novel by themselves. The combined adaptive scheduling and verified skill reuse mechanism is a research hypothesis, not a proven original contribution.


## Hardware-Aware Intelligence Architecture (HAIA)

RHIA should map cognitive functions to hardware according to workload characteristics, not model size or an assumed intelligence hierarchy. CPU is a candidate for the professor/coordinator role: branching logic, scheduling, tool orchestration, knowledge lookup and small sequential operations. GPU is a candidate for neural inference, training, batched candidate evaluation and large matrix operations. Helpers may be full-scale AI systems or ordinary programs. A large reasoning model may itself run more efficiently on GPU.

```mermaid
flowchart TD
 C[CPU coordinator and scheduler] --> A[GPU AI specialists and batched inference]
 C --> B[CPU tools and knowledge retrieval]
 C --> D[Remote CPU GPU or accelerator hosts]
 A --> V[Integrate and verify results]
 B --> V
 D --> V
 V --> C
```

Four optimization levels: functional decomposition, algorithmic substitution with verified tools, hardware-aware placement, and distributed task/pipeline parallelism. Overlap reasoning, execution and response generation across independent requests with bounded queues and backpressure. Select placement using measured latency, throughput, memory capacity/bandwidth, transfer overhead, energy, queue depth and quality constraints; support CPU/GPU fallback and avoid unnecessary transfers. MCP provides tool interfaces, not automatic scheduling.

Research plan: compare CPU-only, GPU-only where feasible, static hybrid and adaptive hybrid placement on identical tasks and quality thresholds. Measure small versus large operations, batch sizes, model residency, host/device transfers and multi-host communication. Prior informal observation on Xeon E5-2697 v4 / RTX 3050: one small training iteration took approximately 1.100 s with 36 CPU threads, 0.117 s with 4 threads and 0.200 s on GPU; workload and reproducibility details require verification. This motivates benchmarking, not a universal CPU advantage. HAIA is a proposed design, not a validated performance or novelty claim.

## Research plan

First classify fundamental cognitive operations, then compose specialist roles and finally choose implementations. Compare a monolithic model with tools against direct routing, cascades and dynamic delegation. Measure correctness, total tokens, CPU/GPU time, memory, latency, coordination overhead, failures and reuse. Test each component through ablation. A larger number of agents is not evidence of improvement.

## Documentation

| Document | Purpose |
|---|---|
| [Глобальная архитектура](ARCHITECTURE.ru.md) | Global architecture and execution contracts |
| [Архитектура](Архитектура.md) | Recursive decomposition of specialists |
| [Models and tools](MODELS.md) | Candidate models and tools |
| [Маршрутизация](Маршрутизация.md) | Request routes and benchmark alternatives |
| [Вниматель](Вниматель.md) | Mandatory local attention function |
| [Потребности интеллекта](Потребности%20интеллекта.md) | Functional needs and cognitive workflow optimization |
| [Исследователь-концептуалист](Роль%20основного%20интеллекта%20—%20исследователь-концептуалист.md) | Candidate role for powerful general reasoning |
| [Мотивация и значимость](Мотивация%20и%20значимость.md) | Functional motivation and significance assessment |

## Related projects

- [AI Coprocessor](https://github.com/denis-linux/ai-coprocessor) — minimum sufficient computation and reasoning–generation separation.
- [Neuroprocessor](https://github.com/denis-linux/neuroprocessor) — verified procedural memory and reuse.

## Status

Research architecture proposal, not a demonstrated AGI. Model assignments, performance benefits and scientific novelty remain to be established. No system-level benchmark has been performed.

**Use intelligence where it is necessary. Delegate everything that can be delegated reliably.**


## Edge model-to-role map

[Готовые модели и распределение интеллектуальных ролей (RU)](EDGE-MODEL-ROLE-MAP.ru.md) — Professor, specialized GPU workers, task contracts, deployment stages and the next study of non-LLM alternatives.

## Experimental runtimes — llm.asm

[ASM Runtime Research](experiments/asm-runtime/README.md) investigates assembly inference and training as a candidate NeuroProcessor backend. Start with a matched-weight CPU benchmark against llama.cpp; select its cognitive role only after validation on our hardware. [Installer and benchmark](experiments/asm-runtime/bench-cpu.sh). Status: experimental, not integrated into the canonical hierarchy.


## Distributed Context Intelligence / Распределённый контекстный интеллект

[DCI concept / Концепция распределения специализированных моделей по мобильным телефонам](./distributed-context-intelligence.md)


## Research frontier: adaptive procedural skills

[Frontier-first incubation protocol](https://github.com/denis-linux/methodology/blob/main/knowledge-frontier-methodology.md) — start from verified limitations of existing work, generate hypotheses, test against strong baselines. Candidate research question: adaptive skill granularity and representation (whole procedure, subtask, executable tool) under a fixed LLM and resource budget. Compare against [SkillLearnBench](https://arxiv.org/abs/2604.20087), [ContinualSkillBench](https://arxiv.org/abs/2608.03874), [procedural memory](https://arxiv.org/abs/2606.23127) and [cross-task skill transfer](https://arxiv.org/abs/2608.20274). Measure held-out transfer, negative transfer, total learning/inference cost, latency and RAM; preserve RHIA tiers. Candidate only, novelty and experiments pending; initial search based on abstracts.

## Experience-driven learning

- [Experience-Driven AI Employee — постоянная память, обзор методов и план эксперимента](EXPERIENCE-DRIVEN-AI-EMPLOYEE.md)


## Sequential Dialogue Learning (SDL)
[Интеграция в ИИ-сотрудника](EXPERIENCE-DRIVEN-AI-EMPLOYEE.md) — последовательный импорт опыта из диалогов, версионируемые правила и checkpoint, независимая проверка и повторное использование в RHIA. Проект.

## Интеграция с автономным исполнителем
[Architecture: PUA integration](https://github.com/denis-linux/architecture/blob/main/docs/11-professional-unit-architecture.md) — отображение LLM1/LLM2, CCS, OpenViking, навыков и проверки на существующие Controller, TAP, Executor, Verifier и Learner. AGI остаётся каноническим источником контрактов.


## Existing Narrowly Specialized AI Models

[Python and C specialist model catalog](NARROWLY-SPECIALIZED-AI-MODELS.md) — 15 candidate language-focused models, source links, parameter counts, estimated weight sizes and unmeasured speed ranges, edge deployment shortlist and independent benchmark protocol. Research snapshot; model claims and local performance require verification.


## Developers — progressive AI development team

[Developer role directory](developers/README.md) — candidate comparisons, strengths, limitations, resource estimates and acceptance tests for [Python developer](developers/PYTHON-DEVELOPER.md), [C developer](developers/C-DEVELOPER.md) and [technical lead](developers/TEAM-LEAD.md). Proposed deployment tiers; local performance unvalidated.

## Experience-driven response generation (IRG/1)
[Бесконечная генерация ответа](RESPONSE-GENERATION.md): retrieval of human response experience, intention-driven revision and verification, bounded internal iteration and actual dialogue feedback. Proposed module preserving Mini-AI → Assist → Advisor. [Scientific novelty search protocol](https://github.com/denis-linux/algorithm-factory/blob/main/SCIENTIFIC_NOVELTY_ALGORITHM.md) is available for research tasks; no implemented capability claimed.

## OEL — масштабируемое усвоение опыта
[Out-of-core Experience Learning](OUT_OF_CORE_EXPERIENCE_LEARNING.md): потоковый импорт, полный обход, RLM, внешняя память и проверяемые навыки. Проект расширения CCS/CBC/FNA, не реализовано.


[Universal Experience Evolution](UNIVERSAL-EXPERIENCE-EVOLUTION.md)

## Optimization — mobile and embedded inference
[Optimization catalog](optimization/README.md) · [SBGS/1 — Semantic Block Generation and Selection](optimization/semantic-block-generation.md): adaptive word/phrase/response selection for human input and locally verified semantic-block IDs/templates for avoiding repeated decode where possible. Preserves AU/MDI and tier permissions; latency, energy and semantic fidelity require matched-quality benchmarks. Proposed, not implemented.

## RIM/1 — двигатель вопросов и развитие потенциала
[RIM/GPE](https://github.com/denis-linux/methodology/blob/main/infinite-recursive-improvement.md), [CDMM](https://github.com/denis-linux/methodology/blob/main/cross-domain-optimization.md): вопрос → независимое свидетельство → проверка → следующий пробел; поиск готовых механизмов в других науках. Интеграция: [методологии](METHODOLOGY-INTEGRATION.md). Не давить на источники и не подменять доказательства желаемым ответом; ограничивать бюджет.

## Следующий проект — Simulation
[Simulation / SPE/1](SIMULATION-PROJECT.md): наблюдение реальных процессов → модель среды → альтернативные будущие траектории → выбор → разрешённое исполнение → проверка. Футбольный и рабочий пилоты, исследовательский вопрос, не доказанная новизна.

## PEL/1 — от запроса к проверенному результату без ручных промежуточных шагов
[Simulation / PEL/1](SIMULATION-PROJECT.md): инструменты обмениваются результатами через контроллер, исправляют ошибки в пределах бюджета и прогнозируют альтернативы только при полезности. Guidance для человека и authorized execution для агента. Проект.

## GAM/1 — игры как лаборатория интеллекта
[Методология](https://github.com/denis-linux/methodology/blob/main/game-algorithm-transfer.md): извлекать алгоритмы из шахмат, го и других формальных сред, проверять перенос на новые задачи. Связано с AID и Simulation. Проект.

## LAH/1 — применение интеллекта в жизни
[Life Application Hub](https://github.com/denis-linux/algorithm-factory/blob/main/life-application-hub/README.md): алгоритм → конкретная реальная ситуация → действия → проверка → обучение переносу. Связано с AID, GAM, Simulation. Проект.

## Measurable AGI roadmap
[Roadmap](MEASURABLE-AGI-ROADMAP.md): demonstrate new skills and transfer from external experience and online feedback; compare fixed-weight retrieval, learning and hybrid approaches; profile end-to-end execution. No demonstrated AGI.


## PLN/1 — персональная языковая модель на смартфоне
[Архитектура и три эксперимента](PERSONAL-LANGUAGE-NEUROPROCESSOR.md): персонализация из опыта, исправление ошибочных представлений и обучение неизвестному языку с зерна. Локальная память, независимая проверка, минимальные ресурсы. Проект, не измерено.

## ETU/1 — опыт в практический результат
[Experience-to-Utility](EXPERIENCE-TO-UTILITY.md): раздельные способности поиска, памяти, смысла, абстракции, планирования и переноса; результат прежде описания пути, независимая проверка и адаптивный бюджет контекста. Расширяет существующие нейропроцессоры, гипотеза.

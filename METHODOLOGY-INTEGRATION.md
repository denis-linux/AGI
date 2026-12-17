# RHIA — Methodology-driven experience and capability architecture

Status: architecture specification / not implemented or benchmarked. 2026-12-15.
Source catalogue: [methodology](https://github.com/denis-linux/methodology), README blob 0a58ea179a080af1cd9e40464e47676cdd98df6c. This revision maps the 62 numbered entries and three supplementary links at catalogue level and integrates the ten latest methods explicitly. Existing [canonical tiers](TIERS.ru.md), [25 logical processors](NEUROPROCESSOR-ARCHITECTURE.md) and [distributed context](DISTRIBUTED-CONTEXT.md) remain authoritative for permissions. No new tier, no requirement to load one model per function.

## 1. Unified architecture

```mermaid
flowchart TD
 U[User request] --> S[Semantic preprocessor / SDM]
 S --> M[Mini-AI selector]
 M --> K{Verified instruction or skill sufficient?}
 K -->|Yes| T[Deterministic tool or direct answer]
 K -->|No| A[Assist: one LLM plus software]
 A -->|Unresolved| D[Advisor: generative specialists]
 A --> V[Independent verification]
 D --> V
 T --> V
 V -->|Accepted| O[Response]
 V -->|Failed| F[Bounded repair or escalation]
 F --> M
 V --> Q[Execution trace queue]
 C[Authorized chat exports] --> Q
 P[Authorized scientific papers] --> Q
 Q --> E[Experience extraction and source verification]
 E --> X[Episode and error memory]
 X --> H[Instructions and algorithms]
 H --> B[Tool discovery or candidate creation]
 B --> G[Sandbox tests and approval gate]
 G -->|Verified and authorized| R[Versioned skill registry]
 R --> K
 G -->|Rejected| X
 X --> Y[BER: causal paths and research gaps]
 Y --> Z[IRI: evolutionary improvement archive]
 Z --> B
```

Runtime loop solves requests; learning loop processes experience; research loop acquires external knowledge; improvement loop evolves methods. Queues are durable and bounded. These are logical services, not always-running models. Learning and research consume only explicitly authorized inputs and budgets; idle workers stop or wait with backoff.

## 2. Functional integration (reuse existing processors)

| Module | Existing owners | New contract / methodology |
|---|---|---|
| Semantic compiler | Understanding, Deabstraction, LMA | SDM: original text + literal/figurative candidates + intent, slots and uncertainty |
| Minimum sufficient executor | Coordinator, Optimization, Tool Discovery | NCO, AMM: rules, retrieval, scripts, then tier escalation |
| Experience miner | Learning, Memory, Attention | EEA, EDM-2, AEM-2: evidence-linked task episodes, cross-chat merging |
| Error memory | Critic, Verification, Learning | REDI: errors, causes, fixes, regression tests |
| Scientific experience miner | Research, Novelty, Attention | SEE: paper evidence, methods, results, limitations |
| Causal evolution graph | Causality, Forecasting, Reverse Engineering | BER: four modes, alternative paths |
| Skill compiler | Algorithm, Automation, Tool Creation | RSE, RII, RAC, RASI: instructions to tested programs |
| Evolution manager | Metacognition, Optimization, Verification | IRI: branches, plateau diagnosis, independent selection |
| Methodology registry | Methodology, Research | versioned source, applicability, inputs/outputs, criteria, examples, executor and tests |
| Human dependency analyzer | Coordinator, Planning, HDA | MAM, ATR, MCIM: eliminate unnecessary questions and work without bypassing consent |

### Tier policy
Mini-AI receives all ordinary requests. A deterministic preprocessor may run before Mini-AI; it does not bypass permission checks or choose irreversible actions. Mini-AI selects verified skills or escalates. Assist has one generative model and software/non-generative retrieval; no nested generative helpers. Advisor alone orchestrates generative specialists (including large-scale extraction and critique when needed). Batch research and improvement jobs use the same policy controller, not an unrestricted backdoor. Shared weights with independent contexts are optional.

## 3. Semantic IR and computation offloading

```json
{
  "schema_version": 1,
  "original": "Мы упёрлись в стену",
  "interpretations": [
    {"meaning": "current optimization has plateaued", "rule_id": "idiom-001", "status": "candidate"},
    {"meaning": "physical obstruction", "status": "candidate"}
  ],
  "intent": null,
  "slots": {},
  "constraints": [],
  "context_refs": [],
  "needs_disambiguation": true
}
```

Preserve negation, original text, literal alternatives, unknown slots and source context. Normalize with morphology and pattern rules; do not blindly replace idioms. Candidate actions are not authorizations. For a known context, retrieve a verified instruction, select the least costly authorized executor that meets acceptance criteria. Escalate if uncertainty or verification failure remains. New rules proposed by LLM enter quarantine; test literal/figurative, negative and out-of-domain examples before promotion. Measure end-to-end accuracy, latency, CPU/GPU, tokens and fallback frequency. Longer normalized text is not necessarily cheaper.

## 4. Experience as a first-class typed record

```json
{
  "schema_version": 1,
  "episode_id": "example-001",
  "source_refs": [],
  "goal": null,
  "context": {},
  "criteria": [],
  "constraints": [],
  "assumptions": [],
  "actual_timeline": [],
  "observed_results": [],
  "failed_paths": [],
  "errors": [],
  "causes": [],
  "fixes": [],
  "successful_path": [],
  "lessons": [],
  "principles": [],
  "instruction_candidates": [],
  "algorithm_candidates": [],
  "automation_candidates": [],
  "open_questions": [],
  "status": "unverified"
}
```

Each factual claim carries document/chat ID, message or page locator, source version and evidence status. Each cause is observed, inferred or unknown; an assistant claim of execution is not execution evidence. Retain the original trajectory separately from a cleaned reproducible path and from proposed improvements. Preserve failed attempts, parameters, measurements, applicability and contradictory findings. Not all records must produce tools.

### Own experience (AEM-2 / EEA / REDI)
Import authorized ChatGPT exports and internal execution traces; preserve branches and immutable source IDs, split by token budget with overlap, extract episodes, link across chats, audit coverage against originals. Deduplicate by stable IDs and version/hash; maintain checkpoints and error queues. Never assume a universal API to retrieve all personal ChatGPT chats. Raw data stays private; redact secrets from derived records; no external LLM transfer without authorization.

### External experience (SEE)
Maintain journal identity/ISSN and time-dependent VAK list membership; discover papers from authorized sources (journal sites, CyberLeninka, eLIBRARY, Crossref/OpenAlex, etc.). VAK is a journal list, not a complete article archive. Parse PDF/HTML with GROBID/PyMuPDF or OCR as needed. Extract problem, baseline, hypothesis, method steps, parameters, experiments, results, uncertainty, limitations, failures if documented, lessons and open problems. Verify page/table references, preserve reported versus independently reproduced status. Respect access and rate limits. Deduplicate DOI/hash, checkpoint after each article. Compare across studies without merging conflicting outcomes. Use the same episode format with scientific metadata extensions.

## 5. From experience to capabilities
Select reusable lesson; search existing methods and tools; extract the clean path; define preconditions, inputs, steps, outputs, failure branches and acceptance tests. Algorithmator formalizes procedures; Tool Creation only builds missing capabilities. Sandbox generated code with least privilege, timeouts, resource and network limits. Independent verification checks correctness, regression, safety and measured benefit. Registry lifecycle: proposed → tested → approved → active → deprecated/rolled_back. Activation requires policy-defined authorization; never let a candidate modify its own tests or permission boundary. Next similar request should use the verified skill on the lowest sufficient tier.

## 6. BER — reconstruct and forecast
Store a directed causal graph with nodes describing state, needs, constraints, tools and results. Edges include causal hypothesis, prerequisites, source evidence, time and status. A: known start → forecast alternatives; B: known end → reconstruct plausible predecessors; C: known middle → both; D: known endpoints → connect forward/backward paths. Check feasibility and chronology forward; do not invent historical facts. Forecasts are hypotheses; evaluate prospectively. Recurse on residual human effort or technical bottlenecks to generate candidate instruments. Use RCF, PRL, ARM, TRIZ-like operators, research memory and independent tests. Example: manual arithmetic → calculator → programmable computer → software tools → AI coding assistance; illustrative logical chain, not exact history.

## 7. IRI — open-ended improvement without uncontrolled execution
Maintain an evolutionary archive (candidate ID, parent IDs, change operator, benchmark, constraints, evidence, status, rollback reference). Select diverse/Pareto-efficient branches. Improve parameters, operations, algorithms, architecture, methodology, optimizer, then evolution strategy. Define plateau by preregistered window, meaningful delta and measurement uncertainty. Diagnose noise, resource limits, search saturation or theoretical limits. Change operators, restart, combine branches, expand research or improve optimizer. Suspend exhausted branches with checkpoint; resume on new evidence or resources. Protect independent test sets and authorization. No guarantee of unbounded gains, no self-modification of control boundaries. PFI covers model-learning plasticity; IRI covers algorithm/workflow evolution, not interchangeable.

## 8. Methodology catalogue coverage map
This is a catalogue-level assignment, not a claim that every method has been implemented or that every underlying document was read in full in this revision.

| Catalogue IDs / methods | RHIA application |
|---|---|
| 1 RFR, 4 AFR, 11 GFM, 40 AMM | goal, acceptance criteria, baseline-first, minimal action |
| 2 PFD, 6 BDO, 12 IIM, 15 CFM, 16 UIC, 34 RDI | profile, clean, diagnose failed paths, iterate |
| 3 RUR, 5 AEM, 20 TFM, 31 EAM, 39 AFR-A | tool discovery and reuse before building |
| 7 RAM, 9 CDO, 14 TRM, 17 HOM, 21 FMD, 28 PS, 50 ARM | analogy, transfer, alternative representation, mechanism reconstruction |
| 8 NFR, 19 HDRI, 41 RND, 46 IRDNS, 47 Novelty Algorithm | research frontier, hypotheses and technology opportunities |
| 10 LSM, 26 ML | sandbox/simulation and counterfactual evaluation |
| 13 PRL, 38 RCF, 58 BER | evidence-linked causal paths, future and past |
| 18 MDM, 48 Methodology Generator | method discovery, candidate synthesis, deduplication and testing |
| 22 SM, 32 ADD | observable triggers and attention; no unsupported causal inference |
| 23 IDR, 24 SOI, 27 FAR, 29 CR | human-oriented ideation analogues; optional computational diversification, not literal sleep or consciousness modules; hypotheses only |
| 25 NVT | graphs, visual/spatial intermediate representations |
| 30 EDM, 37 SDA, 45 RASI, 51 EFI, 53 REDI, 54 EEA, 57 SEE, 59 EDM-2, 60 AEM-2 | experience acquisition, learning, instruction and skill compiler |
| 33 DAIR | independent critic and verifier, generative delegation only at Advisor |
| 35 MCIM, 36 POM | progress map, trade-offs, side effects and human choice |
| 42 NPC, 43 RII, 44 RAC, 55 IRI, 56 RSE | evolutionary improvement and reusable systems |
| 49 DCM | distributed context network with bounded evidence exchange |
| 52 FFIM | personal human objective, not universal AGI policy; apply only if explicitly selected |
| 61 SDM, 62 NCO | semantic compiler, symbolic offloading and minimum sufficient execution |
| Supplementary MAM, ATR | human friction reduction and autonomous task resolution within permissions |
| Supplementary life-signal interpretation | observable evidence and alternative hypotheses only; not a privileged source of truth |

## 9. Implementation roadmap and benchmarks
- P0: baseline direct LLM and verified simple tools; typed request/result, policy, source IDs, SQLite/FTS5 and audit log.
- P1: SDM/NCO with Python rules and Mini-AI selector; fallback and verification. Benchmark literal/figurative accuracy, task success, latency and resource use.
- P2: import one chat then authorized exports; experience schema, errors and success paths, cross-chat links, independent audit.
- P3: instruction/skill compiler, sandbox, regression suite, versioned registry; replay Linux tasks with known errors.
- P4: SEE one paper then batches; source verification, VAK journal metadata and deduplication.
- P5: BER graph, four-mode benchmark, prospective predictions.
- P6: IRI archive and plateau strategy; compare fixed optimizer at equal budget, evaluate regressions and cost per verified improvement.
- P7: distribute measured bottlenecks via existing DCN/HAIA; do not assume speedup or allocate all models at once.

Acceptance metrics: success on held-out tasks, repeated-error rate, experience extraction precision/recall, source fidelity, skill reuse, human interventions, latency, CPU/GPU time, peak RAM/VRAM, tokens, cost and recovery. No invented percentages. Use ablations against direct LLM, retrieval-only, rules-only, cascaded routing and learning-disabled controls. Preserve fixed independent tests, versioned baselines and reproducibility.

## Русское резюме
AGI получает собственный и чужой опыт, структурирует его, выделяет успешный путь и ошибки, превращает знания в инструкции, алгоритмы и проверенные инструменты. Семантический препроцессор разгружает нейросеть; Mini-AI выбирает подходящий готовый навык, Assist решает задачи программами, Advisor исследует неизвестное и делегирует генеративным специалистам. BER восстанавливает прошлое и прогнозирует ветви будущего, IRI улучшает алгоритмы и сам улучшатель. Все модули логические, права и независимый контроль сохраняются. Реализация и измерение выигрыша — отдельные этапы.


## Tool-first task simplification / Главный принцип инструментального интеллекта — 17.12.2026
Автор идеи: Денис Коновалов. Статус: архитектурное требование, не реализованный или измеренный эффект.

**ПРЕЖДЕ ЧЕМ РЕШАТЬ ЗАДАЧУ, ИИ ДОЛЖЕН ОПРЕДЕЛИТЬ, КАК ВЫПОЛНИТЬ ЕЁ ПРОЩЕ ДЛЯ СЕБЯ, БЫСТРЕЕ, ТОЧНЕЕ И НАДЁЖНЕЕ.** Интеллект сохраняет способность самостоятельно рассуждать, но не обязан выполнять операции собственными весами. Главная функция — понять цель, выбрать готовые инструменты, распределить операции, проверить и объединить результаты. Большой каталог инструментов — расширение доступных способностей, а не требование загружать все инструменты в контекст или вызывать их для каждого запроса.

### Контракт маршрутизации
1. Определить цель, критерий приёмки, ограничения, бюджет и полномочия; проверить ранее накопленный опыт и готовые навыки.
2. Сравнить прямой ответ с программным fast path, поиском, извлечением памяти, специализированным алгоритмом и делегированием. Нехватка информации → поиск/оператор памяти; нехватка способности → инструмент или разрешённый специалист; повторяемая операция → проверенный навык. Нехватка инструмента → поиск готовой реализации, композиция, затем минимальная разработка в рамках полномочий.
3. Выбрать минимально достаточный исполнитель, который удовлетворяет обязательным критериям качества, безопасности и точности. Минимизировать полную задержку, токены, CPU/GPU, память, стоимость и риск ошибок с учётом поиска, маршрутизации, вызова и проверки. Для простых задач прямой ответ может быть дешевле. Не использовать инструмент только ради использования.
4. Вызывать инструменты по схеме, с минимальными аргументами и доступом; проверять единицы, формат, ошибки, актуальность источников и результат. Независимые операции допускают параллельность в пределах ресурса; запрещены бесконечные цепочки и расширение прав. Существующие ограничения Mini-AI → Assist → Advisor и локальный приоритет AU/1 сохраняются.
5. При ошибке исправлять только затронутую операцию; при отсутствии проверяемого решения возвращать честный частичный результат. Сохранять проверенные навыки, показатели, условия применимости и отрицательный опыт.

Пример: вычисление 137 × 248 лучше передать проверенному калькулятору (33976), если это дешевле и надёжнее генерации. Однако неверные аргументы, единицы и интерпретация всё равно могут дать ошибку. Для поиска фактов нужен источник, для SQL — разрешённый запрос к БД, для повторяемой обработки — скрипт. Тысячи инструментов доступны через индекс capability → schema → permissions → tests → cost; извлекать только релевантные. Не создавать отдельный нейропроцессор без измеренной необходимости.

```mermaid
flowchart TD
 A[Задача и критерий] --> B[Оптимизация способа решения]
 B --> C[Поиск навыка или инструмента]
 B --> D[Прямой ответ]
 C --> E[Исполнение или разрешённое делегирование]
 D --> F[Проверка результата]
 E --> F
 F --> G[Ответ и накопление опыта]
```

Проверка гипотезы: сравнить direct LLM, фиксированный набор инструментов и выбор из индексируемого каталога на одинаковых независимых задачах. Метрики: точность, доля ошибок, p50/p95 задержки, токены, ресурсы, стоимость, вызовы, неверная маршрутизация и отказы. Сравнить при одинаковых требованиях; проверить случаи, где инструмент увеличивает задержку или риск. До эксперимента ускорение не установлено.

Методологии: [Tool-First Intelligence Guide](https://github.com/denis-linux/methodology/blob/main/tool-first-intelligence-guide.md), [Reuse-First Research](https://github.com/denis-linux/methodology/blob/main/reuse-first-research.md).

EN: Before solving a task, optimize its execution method for simplicity, latency, accuracy and reliability. Retrieve verified experience and select the minimum sufficient executor: direct reasoning, deterministic tools, retrieval, or authorized specialists. Index capabilities and retrieve only relevant tools. Validate results and measure end-to-end costs and error rates. Preserve existing tier permissions and local-first policy; benefits remain untested.


## Result-first cross-layer optimization and experience specialization — 17.12.2026
Author: Denis Konovalov. Proposed; no claim of deployed superbrain or ideal performance. Start at final user-visible function, measure end-to-end, then explore task elimination, tools, task distribution, specialist roles, private experience, multi-token/speculative decoding, model operators and hardware. Switch abstraction levels at measured plateau; retain low-level alternatives. Tokenizer segmentation is distinct from proposing and verifying multi-token continuations. Compare direct model, local tool-assisted Unit, 2/4/20 CPU hosts on independent and dependent tasks; measure p50/p95 latency, throughput, quality, RAM, network, energy and error rates. Twenty nodes do not imply twentyfold speedup or large-model quality. Existing AU/1 and tier permissions remain authoritative. See [RCO](https://github.com/denis-linux/methodology/blob/main/bottleneck-driven-optimization.md) and [TTA](https://github.com/denis-linux/methodology/blob/main/scientific-novelty-methodology.md). Research automation compiles documented trajectories into verified tool workflows, not fabricated scientific findings.

## RIM/1 — Question Engine and intelligence development
RIM/GPE: identify evidence gaps, select informative questions, search independently and update the goal-aligned capability graph; stop on budget or sufficient evidence. CDMM: search domain-neutral failed steps across disciplines before proposing novelty. IFA/HSI: preserve necessary reasoning while offloading service work and exchanging versioned semantic handles. AID: language and programming foundations followed by verified cognitive operator curricula. SLA: adaptive lookahead, correct decisions before deadline, no skipped safety checks. Canonical [RIM/GPE](https://github.com/denis-linux/methodology/blob/main/infinite-recursive-improvement.md), [CDMM](https://github.com/denis-linux/methodology/blob/main/cross-domain-optimization.md), [IFA/SLA](INTELLIGENCE-FIRST-ARCHITECTURE.md), [AID](ALGORITHMIC-INTELLIGENCE-TRAINING.md). Existing tiers and AU/1 permissions unchanged; proposed, not implemented.

## SIS/1 — situated simulation
[Canonical specification](SITUATED-INTELLIGENCE-SIMULATION.md): world model, role and permission contracts, alternative state transitions, independent verification and reflection. Integrates ESG, RIM, GPE, HSI and SLA; no change to AU/1 or tier permissions. Proposed.

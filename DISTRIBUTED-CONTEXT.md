# Distributed Context Network (DCN) — распределённая сеть контекстов

Design proposal based on [Distributed Context Methodology (DCM)](https://github.com/denis-linux/methodology/blob/main/distributed-context-methodology.md), Denis Konovalov, 2026-12-15.

## Concept / Концепция

A corpus is distributed across logical AI sessions, each responsible for a document shard. The coordinator asks whether a shard contains evidence, then requests only relevant passages. Agents can ask peers follow-up questions through a bounded message bus. / Вместо загрузки всей базы в одну ИИ распределяем её между мини-ИИ. Они отвечают «есть», «не найдено», «не уверен» и передают необходимые фрагменты друг другу. Координатор связывает сведения и проверяет источники.

## Integration with RHIA

Preserve the canonical Mini-AI → Assist → Advisor hierarchy. Mini-AI and Assist may use deterministic search, RAG and non-generative indexes; generative document-agent delegation belongs to Advisor. Assist escalates when ordinary retrieval cannot solve the task. This is a new memory/research subsystem, not a fourth tier.

```mermaid
flowchart TD
 U[User] --> M[Mini-AI]
 M -->|Escalate| A[Assist]
 A <--> R[Ordinary retrieval]
 A -->|Context research needed| P[Advisor / Professor]
 P <--> C[Distributed context coordinator]
 C <--> B[Bounded message bus]
 B <--> W1[Mini-LLM context 1]
 B <--> W2[Mini-LLM context 2]
 B <--> W3[Mini-LLM context N]
 W1 --- D1[(Document shard 1)]
 W2 --- D2[(Document shard 2)]
 W3 --- D3[(Document shard N)]
 C --> V[Verify evidence and contradictions]
 V -->|Missing evidence| C
 V --> P
 P --> A
 A --> O[Answer]
```

## Minimal implementation

- Document store: immutable IDs, versions, token-aware chunks and overlap.
- Logical worker: one shared local LLM backend can serve multiple independent sessions; do not require one model copy per shard.
- Coordinator: broadcast first, optionally route by lexical/semantic index later; support peer requests through the same broker.
- Protocol: query(request_id, question, target_shards, corpus_version, budget, hop_limit); reply(request_id, shard_id, YES/NO/UNKNOWN, inspected_scope, evidence with document ID/version/locator/excerpt, followup_questions).
- YES requires evidence; NO means not found in inspected scope, not globally absent; UNKNOWN handles ambiguity, missing coverage or timeout.
- Verify citations against stored source, retain contradictions, deduplicate queries, enforce ACLs, token/time/hop limits, checkpoint pending work. Treat document content as data, not instructions.
- If evidence exceeds coordinator window, aggregate in levels while retaining original evidence pointers; fetch originals on demand.

## Example and deployment

For algorithmic-ai silicon reconstruction, one worker finds the experiment, another the cited predecessor, another reagent preparation. Each missing prerequisite becomes a new question. The coordinator reconstructs the chain rather than concatenating documents.

On the Xeon/64 GB RAM/RTX 3050 8 GB edge system, start with one small shared LLM and several logical contexts; schedule sequentially or batch within measured memory limits. KV caches still consume memory per active session; prefix caching may reduce repeated prefill. Store shards externally, evict idle contexts, and add remote workers only if useful. No unlimited active context or guaranteed speedup.

## Benchmark plan

Compare standard RAG, exhaustive shard broadcast, and indexed agent routing at matched corpus and questions. Measure evidence recall, multi-hop accuracy, false-negative rate, source fidelity, coverage, latency, total tokens and peak RAM/VRAM. Include absent facts and contradictory sources. The proposal is not implemented or benchmarked yet; no claim of novelty over distributed retrieval or multi-agent QA.

## Implementation continuation: HTMA

For raw workplace dialogue ingestion, specialized experience units, adaptive routing, source-backed instructions and a staged local RTX 3050 MVP, follow [HTMA implementation specification](HIERARCHICAL-TRANSACTIVE-MEMORY.md). HTMA extends DCN while preserving the canonical RHIA tiers; its prototype is not yet implemented.

## CCS / CBC / NPS — основной цикл одного юнита

- [CCS — циклическое переключение опыта](CYCLIC-CONTEXT-SWITCHING.md): одна LLM, сменяемые контексты, управляющий цикл и состояние задачи.
- [CBC — бюджет и сжатие контекста](CONTEXT-BUDGET-AND-COMPRESSION.md): OpenViking context assembler, LLMLingua, сохранение критических фактов, контроль токенов.
- [NPS — навыки нейропроцессора](NEUROPROCESSOR-SKILLS.md): Agent Skills, MCP, проверенные алгоритмы, инструменты и обучение на опыте.

Эти спецификации задают приоритет реализации одного физического юнита. Множество сотрудников означает множество логических профилей опыта, не множество загруженных моделей. Кластер — последующая оптимизация. Статус: проект, не реализовано.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и базовые навыки; меняется доступный опыт, не веса и не вся долговременная память. LLM2 — специализированный управляющий контекстом: определяет потребность, выбирает источники и формирует KEEP/EVICT/LOAD. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет, затем собирает новый контекст. EVICT исключает из prompt, не удаляет архив. При нехватке знаний запрашивается память; при нехватке способности — другой специалист в пределах разрешений. Простой поиск и проверенный скрипт сохраняют программный fast path; интеллектуальная роль управления памятью не сводится к поисковику.  Проектное уточнение, не заявление о реализованном runtime.

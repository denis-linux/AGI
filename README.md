# AGI — Recursive Heterogeneous Intelligence Architecture (RHIA)

**Denis Konovalov | Research architecture | December 2026**

An experimental approach to general-purpose intelligence through recursively composed specialist systems rather than a single universal neural network.

[Русская концепция и техническая архитектура](ARCHITECTURE.ru.md) · [Model and tool catalog / Каталог моделей](MODELS.md)

**Use expensive intelligence only where necessary. Learn once, execute repeatedly.**

```mermaid
flowchart TD
 U[Human goals] --> S[Strategist]
 S <--> R[Researcher]
 S <--> A[Architect]
 R <--> A
 R --> X[Specialist organisms]
 A --> X
 X --> T[Algorithms and tools]
 X --> V[Independent verification]
 V --> S
 X <--> M[Procedural and factual memory]
```

Every specialist is a bounded organism: controller, perception, memory, planning, tools, verification and learning. Controllers may share weights while maintaining separate contexts. Recursion ends at deterministic tools or a resource limit.

## Related projects

- [AI Coprocessor](https://github.com/denis-linux/ai-coprocessor): minimum sufficient computation, specialized executors, reasoning-generation decoupling.
- [Neuroprocessor](https://github.com/denis-linux/neuroprocessor): verified procedural memory and reuse without repeated inference.

## Research objectives

1. Identify fundamental cognitive operations and the cheapest sufficient executor.
2. Separate strategic choice, research, architecture and implementation.
3. Delegate calculations, retrieval, testing and execution to specialized tools.
4. Convert verified recurring procedures into reusable programs.
5. Measure total computation per correct task, including coordination, validation and fallback.

## Status

Architecture proposal, not a working AGI or a claim of scientific novelty. Model assignments are initial candidates, not measured optima. No system-level benchmark has been performed. Human goals, permissions and resource limits remain authoritative.

## Research priority: classify before implementing
Separate fundamental cognitive operations (what intelligence does), specialist roles (combinations of operations), and infrastructure (how execution is supported). For each capability document why it is needed, its function, inputs, outputs, and candidate executor. See [Архитектура.md](Архитектура.md) and [global architecture](ARCHITECTURE.ru.md). Self-modification is a later research stage.

## Reasoning–generation separation
A dedicated Response Generator (Отвечатор) converts verified specialist outputs into user-facing language using templates or a suitable language model. Specialists supply facts, evidence and limitations rather than polished prose. See [Архитектура.md](Архитектура.md). Efficiency remains an experimental hypothesis.


## Маршрутизация запросов / Request routing
[Маршрутизация.md](Маршрутизация.md) — пошаговые сценарии, контракты передачи, альтернативные схемы и критерии выбора минимально достаточного маршрута. Гибридная схема является гипотезой до бенчмарка.


## Потребности интеллекта / Functional needs of intelligence
[Потребности интеллекта.md](Потребности%20интеллекта.md) — функциональные потребности ИИ, помощники для поддержания интеллектуального потока и метаоптимизация деятельности. Предварительная концепция, требующая экспериментальной проверки.


## Core intelligence role / Роль основного интеллекта
[Исследователь-концептуалист](Роль%20основного%20интеллекта%20—%20исследователь-концептуалист.md) — proposed specialization for discovering relationships, generating concepts and testable hypotheses while delegating implementation and verification.

## Локальный вниматель / Local attention controller
[Вниматель.md](Вниматель.md) — обязательная функция каждого организма и помощника: строгий выбор фокуса, контекста и приоритетов. Реализация правилами или специализированной моделью; отдельная LLM не обязательна.

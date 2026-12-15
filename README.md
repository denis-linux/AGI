# AGI — Intelligence through delegation

**Recursive Heterogeneous Intelligence Architecture (RHIA)** · Denis Konovalov

```mermaid
flowchart TD
    U["Human: goal or request"] --> D["Dispatcher: choose the sufficient route"]
    D --> K{"Verified skill available?"}
    K -->|Yes| T["Reusable skill or deterministic tool"]
    K -->|No| Q{"Task complexity"}
    Q -->|Specialized| X["Relevant specialist"]
    Q -->|Complex or unknown| C["Strategist / Researcher / Architect"]
    C --> X
    X --> H["Specialist assistants and tools"]
    H --> X
    X --> V["Independent or risk-based verification"]
    T --> V
    V -->|Correction needed| D
    V -->|Accepted| O["Response Generator or direct output"]
    O --> Y["Human: result"]
    V -->|Verified reusable experience| M["Shared memory and skill registry"]
    M -.-> K
    classDef core fill:#174d78,color:#fff,stroke:#174d78
    classDef tool fill:#17654d,color:#fff,stroke:#17654d
    classDef check fill:#80551b,color:#fff,stroke:#80551b
    class D,C,X core
    class T,H,M tool
    class V check
```

**One intelligence does not have to do everything.** Delegate each operation to the unit best suited to it. Use powerful reasoning where it adds value, specialized models where expertise matters, and ordinary programs wherever they are sufficient.

## 1. Divide intelligence into specialized units

```mermaid
flowchart TD
    G["Goal and constraints"] --> D["Coordinator"]
    D --> S["Strategist<br/>Choose direction"]
    D --> R["Researcher<br/>Discover knowledge"]
    D --> A["Architect<br/>Design and decompose"]
    D --> E["Specialist execution"]
    E --> P["Programmer"]
    E --> N["Mathematician"]
    E --> L["Analyst / Forecaster"]
    E --> W["Other specialists"]
    S --> B["Structured results"]
    R --> B
    A --> B
    P --> B
    N --> B
    L --> B
    W --> B
    B --> V["Verifier"]
    V --> O["Response Generator"]
    classDef core fill:#174d78,color:#fff,stroke:#174d78
    classDef check fill:#80551b,color:#fff,stroke:#80551b
    class D,S,R,A,E core
    class V check
```

This is a capability map, not a mandatory sequence. The coordinator activates only relevant units; independent tasks may run concurrently, dependent tasks follow their required order. Specialists can delegate directly within their authorized scope.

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

A general-purpose intelligence should not spend its most expensive reasoning capacity on every calculation, search, formatting operation or repeated procedure. RHIA proposes a system of cooperating cognitive units, each with a defined purpose, input, output, tools, attention and verification contract.

| Unit | Responsibility |
|---|---|
| Strategist | Decide direction within human goals |
| Significance evaluator | Determine whether an action is worth doing |
| Researcher-conceptualist | Discover relationships and generate testable hypotheses |
| Architect | Decompose goals and design interfaces |
| Dispatcher | Select the minimum sufficient route |
| Specialist | Solve a domain-specific problem |
| Local attention controller | Strictly select what each unit must focus on |
| Optimizer | Improve execution of worthwhile actions |
| Verifier | Check evidence, correctness and constraints |
| Response Generator | Express verified results without repeating expensive reasoning |
| Memory and learning | Preserve validated knowledge and reusable skills |

These are logical capabilities, not a requirement to load one model per row. Units may share model weights, use independent contexts, or be implemented by deterministic algorithms.

## Core principles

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

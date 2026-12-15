# AGI — Strategic intelligence through recursive delegation

**Recursive Heterogeneous Intelligence Architecture (RHIA)** · Denis Konovalov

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

The root model is not a universal worker. Its proposed specialization is understanding goals, evaluating significance, choosing direction, allocating resources and making high-level decisions. Research, architecture, mathematics, programming and other domain work belong to specialized units. The hierarchy is one of responsibility, not model size: a specialist may be equally capable or stronger in its domain.

## 1. How tasks and results travel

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
    V -->|Reusable verified skill| M["Shared memory"]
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
| Architect | Decompose goals and design interfaces |
| Dispatcher | Select the minimum sufficient route |
| Specialist | Solve a domain-specific problem |
| Local attention controller | Strictly select what each unit must focus on |
| Optimizer | Improve execution of worthwhile actions |
| Verifier | Check evidence, correctness and constraints |
| Response Generator | Express verified results without repeating expensive reasoning |
| Memory and learning | Preserve validated knowledge and reusable skills |

The strategic core is proposed as a large, highly capable strategy-specialized LLM; the exact model and training approach remain research questions. Other rows are logical capabilities, not a requirement to load one model per row. Units may share model weights, use independent contexts, or be implemented by deterministic algorithms.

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

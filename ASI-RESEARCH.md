# ASI — Artificial Superintelligence research direction

**Research objective:** investigate whether an intelligence system can repeatedly improve its own problem-solving capabilities, transfer knowledge across domains and outperform strong baselines under controlled resource budgets.

ASI means artificial superintelligence: intelligence surpassing human capabilities broadly, not merely a fast chatbot or a collection of agents. This is a long-term research direction, not a claim that AGI or ASI has already been achieved. Existing AGI architecture remains the proposed foundation.

[AGI architecture](README.md) · [Measurable AGI roadmap](MEASURABLE-AGI-ROADMAP.md) · [Public research map](https://github.com/denis-linux/denis-linux/blob/main/RESEARCH-MAP.md)

## 1. Architecture: improve intelligence, not verbosity

```mermaid
flowchart TD
    G["Human-defined goals and constraints"] --> B["Measure current capabilities"]
    B --> D["Identify capability deficit"]
    D --> R["Find existing research and runnable solutions"]
    R --> P["Select minimal intervention and test"]
    P --> A["Candidate A: algorithm or skill"]
    P --> C["Candidate B: architecture or learning"]
    A --> V["Independent evaluation"]
    C --> V
    V -->|Pass| S["Versioned skill and evidence archive"]
    V -->|Fail| F["Diagnose failure and retain evidence"]
    S --> B
    F --> D
    V -->|Budget or safety limit| H["Checkpoint / stop"]
    classDef goal fill:#174d78,color:#fff,stroke:#174d78
    classDef work fill:#554184,color:#fff,stroke:#554184
    classDef verified fill:#17654d,color:#fff,stroke:#17654d
    class G,B goal
    class D,R,P,A,C work
    class V,S verified
```

The proposed improvement loop operates under externally enforced authorization, budgets, versioning, independent tests and rollback. It must not change its own acceptance criteria or expand its permissions. A failed or inconclusive candidate is not an improvement. Open-ended research does not guarantee unbounded growth.

## 2. Eight proposed capability units

| Capability | Research direction | Existing work |
| :--- | :--- | :--- |
| Algorithms | Discover, select, compose and reuse procedures | [Algorithm Factory](https://github.com/denis-linux/algorithm-factory), [GAM](https://github.com/denis-linux/methodology/blob/main/game-algorithm-transfer.md) |
| Memory | Retrieve relevant experience and preserve provenance | [FNA](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md), [Neuroprocessor](https://github.com/denis-linux/neuroprocessor) |
| Perception | Convert observations into usable states | [Simulation](SIMULATION-PROJECT.md), RST concept |
| Attention | Select useful information and allocate compute | [IFA](INTELLIGENCE-FIRST-ARCHITECTURE.md), [ALG-0083](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0083.json) |
| Understanding | Extract causal and semantic mechanisms | [HSI](SEMANTIC-INTELLIGENCE.md), [CDMM](https://github.com/denis-linux/methodology/blob/main/cross-domain-optimization.md) |
| Prediction | Compare future states and adaptive horizons | [Simulation / SPE / PEL](SIMULATION-PROJECT.md), SLA in [IFA](INTELLIGENCE-FIRST-ARCHITECTURE.md) |
| Control | Set goals, plan, coordinate, verify and stop | [GPS / GEM](https://github.com/denis-linux/methodology/blob/main/goal-to-execution-methodology.md), [HDI](HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md) |
| Learning | Acquire skills from experience and feedback | [AID](ALGORITHMIC-INTELLIGENCE-TRAINING.md), [EFI / EEM](https://github.com/denis-linux/methodology/blob/main/experience-first-intelligence.md) |

This is a proposed engineering decomposition, not an exhaustive psychological taxonomy. Capabilities overlap. Ponimator, RST and Intelligence Optimizer are concepts discussed in research planning, not verified implementations.

## 3. Methodology and algorithm map

| Method | Practical purpose |
| :--- | :--- |
| [RASI](https://github.com/denis-linux/methodology/blob/main/recursive-ai-self-improvement.md) | Turn repeated reasoning into tested procedures and tools |
| [IRI / GPE / RIM](https://github.com/denis-linux/methodology/blob/main/infinite-recursive-improvement.md) | Improve methods, explore alternatives and resolve evidence gaps within a budget |
| [AIE](https://github.com/denis-linux/methodology/blob/main/autonomous-invention-engine.md) | Extract mechanisms, generate inventions and test candidates |
| [PMBI / IRDNS](https://github.com/denis-linux/methodology/blob/main/scientific-novelty-methodology.md) | Find a runnable parameter-matched baseline, then test minimal scientific contributions |
| [RFO / CBA / PTF](https://github.com/denis-linux/methodology/blob/main/constraint-based-adaptation.md) | Reuse existing technology and adapt it to actual constraints |
| [EFI / EEM](https://github.com/denis-linux/methodology/blob/main/experience-first-intelligence.md) | Extract external experience and validate transfer |
| [CDMM](https://github.com/denis-linux/methodology/blob/main/cross-domain-optimization.md) | Match mechanisms across disciplines rather than copy surface analogies |
| [GAM](https://github.com/denis-linux/methodology/blob/main/game-algorithm-transfer.md) | Extract transferable game algorithms |
| [LAH](https://github.com/denis-linux/methodology/blob/main/life-application-methodology.md) | Adapt algorithms to real human and AI tasks |
| [GPS / GEM](https://github.com/denis-linux/methodology/blob/main/goal-to-execution-methodology.md) | Use goals, end-to-end maps and verifiable milestones |
| [ALG-0042](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0042.json) | Recursive intelligence improvement |
| [ALG-0018](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0018.json) | Scientific novelty search |
| [ALG-0036](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0036.json) | Cross-disciplinary mechanism mining |
| [ALG-0041](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0041.json) | Game algorithm transfer |
| [ALG-0078](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0078.json) | Experience replay and learning |
| [ALG-0079](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0079.json) | Reuse-first optimization |
| [ALG-0081](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0081.json) | Hierarchical semantic prediction |
| [ALG-0082](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0082.json) | Goal-directed potential evolution |
| [ALG-0083](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0083.json) | Intelligence-first resource allocation |

[Full methodology library](https://github.com/denis-linux/methodology) · [Canonical algorithm index](https://github.com/denis-linux/algorithm-factory/blob/main/index.json) · [Life Application Hub](https://github.com/denis-linux/algorithm-factory/tree/main/life-application-hub)

## 4. Related research directions

- [Parallel heterogeneous execution](HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md): independent specialists and programs; measure total compute and latency rather than assuming linear scaling.
- [Semantic communication](SEMANTIC-INTELLIGENCE.md): structured meaning handles with full definitions, adaptive resolution and a separate concept-prediction hypothesis.
- [Real-time learning and prediction](KEEN-RESEARCH-ALIGNMENT.md): reproduce the attributed Physical Atari upstream baseline, then test timing and adaptation.
- [Practical Idea Generator](https://github.com/denis-linux/practical-idea-generator): find applications for existing research.
- [Scientific Novelty Search](https://github.com/denis-linux/ai-scientific-novelty-search): retrieve prior art and candidate research gaps.
- [Learning from Feedback](https://github.com/denis-linux/ai-learning-from-feedback): external experience and rule acquisition, distinct from weight updates.
- Intelligence Security (concept): defend against information overload, unreliable data, prompt injection, memory corruption and resource exhaustion. Test on authorized controlled tasks; no manipulation of people.

## 5. Evidence and milestones

| Stage | Acceptance criterion | Current status |
| :--- | :--- | :--- |
| 0. Existing foundation | Select runnable baseline and freeze evaluator | Selection/reproduction pending |
| 1. Capability | Demonstrate one newly acquired skill | Pending controlled experiment |
| 2. Transfer | Skill works on held-out task families | Pending |
| 3. Efficiency | Matched-quality improvement in total cost | Pending system-level benchmark |
| 4. Improvement loop | Candidate updates beat fixed baseline across repeated tests without regressions | Pending |
| 5. General intelligence | Broad and deep performance across independently evaluated domains | Not demonstrated |
| 6. Superintelligence | Broad performance beyond relevant human expert baselines, with reliability and safety evidence | Not demonstrated |

Existing supporting evidence: [AI for Slow PC](https://github.com/denis-linux/ai-for-slow-pc) contains reported preliminary inference tests; [Neural Network Optimization in C](https://github.com/denis-linux/neural-network-optimization-c) contains experimental implementations; [Neuroprocessor](https://github.com/denis-linux/neuroprocessor) describes initial executable-skill experiments. None establishes ASI.

**Immediate next experiment:** follow PMBI/GPS, reproduce a ready baseline, isolate a single measurable capability deficit, test an improvement against a frozen evaluator and record results including failures. Compare direct model + tools, experience retrieval and bounded learning at matched budgets. Use parallel research only when it measurably reduces total time or improves quality.

## Русское резюме

ASI — искусственный сверхинтеллект. Наше направление — исследовать механизмы, которые позволяют интеллекту приобретать и проверяемо улучшать способности: алгоритмы, память, внимание, понимание, прогнозирование, управление и обучение. Сначала готовая рабочая основа, затем измеримый недостаток, минимальное изменение, независимая проверка и сохранение опыта. Не утверждаем достижение AGI или ASI, пока нет соответствующих доказательств.

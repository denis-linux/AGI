# Functional Intelligence Architecture (FIA)
16 December 2026 | RHIA extension | Research specification, not implemented.

## Principle
Separate solving, prospective prediction, retrodiction, functional affect, goal selection, verification and experience. These are logical functions, not necessarily separate LLMs, processes or hardware. User values and permissions remain authoritative. Functional affect is computational prioritization, not subjective experience or external communication. No metaphysical assumptions are required.

## Integration
Preserve Mini-AI → Assist → Advisor. Mini-AI routes and executes verified skills, including cheap scoring. Assist uses one LLM plus deterministic tools, retrieval, causal/statistical models; no nested generative helpers. Advisor can delegate independent candidate plans and causal hypotheses to specialists. CPU-first reference implementation; GPU optional for embeddings or model inference based on measurements. Reuse existing Forecaster, Retrodictor, attention, planner, verification and memory neuroprocessors. Add FAC as a logical interface, not a mandatory new model.

```mermaid
flowchart TD
 O[Observation or request] --> W[State and evidence]
 W --> A[Functional affect: significance]
 A --> G[Authorized goal selection]
 G --> I[Reasoner: candidate solutions]
 W --> R[Retrodictor: possible causes]
 R --> I
 I --> F[Forecaster: consequences]
 F --> D[Decision and policy gate]
 D --> X[Tool execution]
 X --> V[Independent verification]
 V --> M[Verified experience]
 M --> W
 V --> A
 F --> A
```

## Contracts
- Perception: observation, timestamp, source, confidence, missing data.
- Understanding: semantic state, task, constraints, assumptions.
- Intelligence/reasoner: given state and goal, return candidate actions, prerequisites, costs and evidence; prefer verified skills before synthesis.
- Forecaster: given state/action/model/horizon, return outcome distribution, uncertainty, assumptions, model version. Distinguish observational prediction from interventions. Abstain when model unsupported.
- Retrodictor: given observations, model and prior, return ranked alternative causal chains, likelihood, counterevidence, missing discriminating observations. P(H|O) proportional to P(O|H)P(H). Test forward and avoid inventing history. Backward planning for a desired future is distinct from inferring actual past.
- FAC: given state, candidate goals, forecast, verified progress and resources, output bounded vector of relevance, novelty, information gain, progress, risk, cost and uncertainty. No claims of feelings.
- Goal manager: generate bounded subgoals inside authorized objectives; score, select or abstain, preserve deadlines and constraints. Cannot rewrite top-level values or permissions.
- Attention: prioritize evidence and allocate token/time budgets based on FAC and task relevance; not equivalent to transformer attention.
- Executor: only authorized tools, sandbox for experiments, dry-run by default for consequential actions.
- Verifier: independent tests, provenance, counterexamples; do not let self-assessed reward certify success.
- Experience: record goal, evidence, actions, predicted and actual outcome, error, resource use, test and version; promote only verified reusable skills.
- Metacognition: detect calibration failures, stagnation and regressions; propose bounded changes, test on held-out tasks, rollback.

## Scientific precedents (primary sources)
1. Richard Sutton (1990), Integrated Architectures for Learning, Planning, and Reacting: https://doi.org/10.1016/B978-1-55860-141-3.50030-4 — Dyna integrates acting, model-based planning and learning. Reuse as action/prediction/experience baseline.
2. Judea Pearl (2010), An Introduction to Causal Inference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2836213/ — structural causal models and counterfactuals. Reuse for backward hypotheses and forward interventions; causal identifiability needs assumptions.
3. Stacy Marsella and Jonathan Gratch (2009), EMA: A process model of appraisal dynamics: https://www.sciencedirect.com/science/article/pii/S1389041708000314 — computational appraisal on causal representations. Closest precedent for FAC coupled with reasoning.
4. Keramati and Gutkin (2014), Homeostatic reinforcement learning: https://elifesciences.org/articles/04811 — internal needs and regulated behavior; analogy for resource budgets, not a claim of biological equivalence.
5. Colas et al. (2019), CURIOUS: https://proceedings.mlr.press/v97/colas19a.html — modular goal learning with progress-based curriculum.
6. Forestier et al. (2022), IMGEP: https://www.jmlr.org/beta/papers/v23/21-0808.html — self-generated parameterized goals, intrinsic rewards, reuse of experience.
These precedents support components, not general intelligence or superiority of the combined RHIA design. No exhaustive novelty claim.

## FAC version 0
Normalize signals to [0,1] with fixed calibration. For permitted goals:
score(g)=wR*relevance + wI*expected_information_gain + wP*learning_progress + wV*expected_user_value - wC*cost - wK*risk.
Hard safety/permission constraints apply before scoring, never traded away. Missing signals are unknown, not zero; escalate or abstain if material. Novelty is a bounded tie-breaker, not truth. Use learning progress or epistemic information gain to avoid chasing irreducible noise. Surprise triggers verification; frustration analogue triggers alternative approach after bounded failures; satisfaction analogue is independently measured improvement; risk triggers caution; curiosity allocates exploration budget. Limit exploration and allow interruption. Avoid reward hacking, proxy gaming, endless exploration and self-generated tasks outside user objectives. Do not equate reward with human emotion.

## Worked example: Linux performance regression
1. Observe: latency rose after deployment; collect timestamps, measurements and config.
2. FAC: high user relevance and uncertainty prioritize diagnosis over unrelated novelty.
3. Retrodictor: candidate causes disk contention, CPU throttling, config change; distinguish evidence from inference.
4. Reasoner: choose non-destructive diagnostic commands and candidate remedies.
5. Forecaster: estimate latency, side effects, resource costs and uncertainty for each remedy.
6. Goal manager: prioritize collecting distinguishing evidence; authorized changes only.
7. Execute diagnostic; verify on repeat workload against baseline.
8. Save only confirmed cause and tested fix; update forecast calibration. If inconclusive, retain alternatives and report uncertainty.
Illustrative example, not measured result.

## Implementation and experiments
Phase 1: Python stdlib dataclasses + JSONL logs, deterministic environment, no model required. Shared state and typed contracts; bounded search; separate verifier. Phase 2: integrate via MCP/tool adapters and existing tier routing, with C port only if profiling warrants. Phase 3: task DAG and parallel workers, measure communication overhead. CPU-only reference on Xeon/64GB; no claim about speed until benchmark.
Experiment A: synthetic causal graph with hidden states and known true cause, compare greedy/beam/Bayesian inference; top-k coverage, calibration, held-out observations, time and memory. Test ambiguous/unidentifiable cases.
Experiment B: gridworld with noisy distractor, rule discovery and Linux diagnostic simulation. Compare fixed goals, random exploration, novelty-only, progress-only IMGEP-inspired baseline, full FAC. Same action and compute budgets, fixed 30 seeds per condition, held-out tasks. Metrics verified solutions/1000 actions, skill transfer, false discoveries, latency, peak RSS, calibration and policy violations. Report confidence intervals, negative results.
Experiment C: ablate forward predictor, retrodictor, FAC, and memory individually; compare same model and tool access. Full system must improve verified task success or cost at matched quality; no improvement means hypothesis unsupported. Independent verifier prevents self-reward confounding.
Experiment D: compare sequential vs parallel independent branches on same workstation; measure end-to-end speedup, throughput and resource contention. No new tools activated without permissions.
Acceptance: zero unauthorized actions in test suite, reproducible logs, held-out gain vs strongest matched baseline, or explicitly report failure. Pre-register thresholds before experiments. No experiments run in this research iteration.

## Methodology lineage
https://github.com/denis-linux/methodology/blob/main/reverse-causal-forecasting.md
https://github.com/denis-linux/methodology/blob/main/bidirectional-evolution-reconstruction.md
https://github.com/denis-linux/methodology/blob/main/emotion-driven-discovery.md
https://github.com/denis-linux/methodology/blob/main/experience-first-intelligence.md
https://github.com/denis-linux/universe-research/blob/main/research/2026-12-16-reconstruction-and-affective-intelligence.md
Related existing specifications: NEUROPROCESSOR-ARCHITECTURE.md, METHODOLOGY-INTEGRATION.md, TIERS.ru.md, EDGE.ru.md.

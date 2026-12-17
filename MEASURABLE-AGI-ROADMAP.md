# Measurable AGI roadmap — 17.12.2026
Independent research proposal by Denis Konovalov. AGI is a contested concept, not established by naming an architecture AGI. Operational criteria: breadth and depth of capability, adaptation to unseen tasks, transfer, learning from evidence; autonomy is separate and bounded. Reference: Morris et al., Levels of AGI, https://proceedings.mlr.press/v235/morris24b.html.
## Direction
Keep RHIA/IFA as optional execution substrate. Core scientific question: can a system acquire a demonstrably new transferable capability from limited external demonstrations and subsequent environmental feedback, at lower total cost than baseline? Separate fixed weights + retrieval, external skill acquisition, and parameter learning. Do not equate any single mechanism with AGI.
## Stages
1. Define independent tasks, frozen acceptance criteria, legal resources and baselines before coding. Reproduce existing Physical Atari fork simulation baseline; https://github.com/denis-linux/physical-atari-rlc is upstream code, not original contribution. Verify current upstream docs and dependencies.
2. Build small observable state/action/reward environments, including unseen task variations. Measure baseline success, reward/time, inference and tool overhead.
3. Add external experience retrieval (EEM), source-conditioned state/action/outcome trajectories and minimal skill execution. Compare no experience, raw demonstrations, adapted procedures and independent test. Respect licenses.
4. Compare bounded online learning (e.g. small tabular RL in toy environments, then upstream RL agents), fixed-policy retrieval, and hybrid at comparable budgets. Measure sample efficiency, retention, held-out transfer, regression and calibration.
5. Introduce predictive planning (SPE/PEL) only where it improves outcome; compare direct action, adaptive lookahead, and fastest sufficient executor; preserve authorization and stop.
6. Compile stable deterministic operations into programs; verify behavior, versioning, failure and rollback. Use profile-guided optimization rather than assuming Python, C, binary or assembly faster for every workload. Binary optimization: distinguish compiled executable latency from low-bit weight quantization; neither is equivalent to improved intelligence. Measure p50/p95 end-to-end time, throughput, memory, energy, correctness, hardware and full preparation cost; verify exact workload and backend. Prefer existing implementations, profile, fix measured bottleneck, ablate, retain only benefit. A future benchmark on the user's actual authorized CPU/GPU is required; no speedup claimed.
7. Test on independent families and sequential changing conditions. Compare simple scripts, pretrained model + tools, experiential agent and hybrid. Publish failures as well as successes.
## First MVP
A small local process-learning environment with reversible actions and injected failures, plus an upstream Physical Atari simulation reproduction as independent RL track. Agent sees only allowed observations; oracle checks outcomes. Demonstrate learning on one task then transfer to unfamiliar variation without manually specifying its solution. No claim of AGI from a single game or benchmark.
## Public alignment
Keen research alignment remains historical/public evidence only. Do not infer inside roadmap or current team membership from old talks. Sutton/Javed new Oak Lab reported in 2026: https://sequoiacap.com/podcast/rich-sutton-and-khurram-javed-why-ai-models-stop-learning-and-how-to-start-it-again ; verify primary current affiliations before external outreach. Direction is independent.
Status: no new model training, no experiment run, no binary benchmark in this task.

## GPS/1 — navigation through research milestones
[Goal, Plan, Signposts](https://github.com/denis-linux/methodology/blob/main/goal-to-execution-methodology.md): keep a coarse start-to-finish roadmap with verifiable milestones and an explicit next action. For AGI research: baseline reproduced → one new capability learned → transfer tested → cost optimized → independent evidence published. These are milestones, not achieved results. Replan on measured deviation; do not generate endless architecture without testing.

## Long-term ASI direction
[ASI research program](ASI-RESEARCH.md) integrates existing capability and improvement methodologies. First demonstrate individual learning, transfer and efficiency; then test the improvement loop. Broad human-expert comparisons require independent evidence. No demonstrated AGI or ASI.

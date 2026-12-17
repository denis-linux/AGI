# Research alignment with Keen Technologies — 2026-12-17
Independent research proposal by Denis Konovalov. No affiliation, endorsement, invitation or inside knowledge implied.
## Public evidence
- Keen research page https://keenagi.com/research/ (accessed 2026-12-17): reinforcement learning, online adaptation, learning from ongoing interaction, continual learning, plasticity, transfer, exploration and physical latency. Upper Bound 2025 is a historical talk, not a 2026 announcement.
- Amii partnership announcement 2023-09-25 https://www.amii.ca/updates-insights/john-carmack-and-rich-sutton-agi : stated goal of a genuine AI prototype by 2030, not a guaranteed delivery date.
- Official talk https://www.amii.ca/videos/keen-technologies-research-directions-john-carmack-upper-bound-2025 (published 2025-07-10): real-time interaction and physical grounding.
- https://github.com/Keen-Technologies/physical_atari : camera observations, physical controls, asynchronous environment, delay/noise and simulator-to-reality gap; authors report benchmark results, not independently reproduced here.
- Existing fork https://github.com/denis-linux/physical-atari-rlc : GitHub metadata confirms parent Keen-Technologies/physical-atari-rlc. Upstream code is not original contribution by Denis. No run or modifications demonstrated in this audit.
## Research direction
Keen's public emphasis is on agents learning from experience, not merely orchestrating pretrained LLMs. RHIA/IFA is initially a systems architecture; retrieval and skill storage are not weight learning. AID is a proposed training curriculum, not demonstrated continual RL. Use LLMs optionally for experiment analysis or high-level planning, not as a substitute for the learning agent. Keep existing AGI architecture intact; create a testable experience-driven research track.
| Existing work | Proposed alignment | Priority |
|---|---|---|
| Physical Atari fork | Reproduce upstream simulation baseline, then measure asynchronous delays and observation staleness | 1 |
| SLA/SPE/Simulation | Deadline-aware action selection and limited predictive planning under latency/noise | 1 |
| AID/GAM | Test whether reusable operators improve learning or transfer in unseen games | 2 |
| ai-learning-from-feedback | Compare external skill memory and actual online parameter learning; evaluate retention separately | 2 |
| IFA/HDI | Decouple observation, learning, action and evaluation only if latency/quality benefit is measured | 3 |
| Ponimator/RST | Offline hypothesis generator, not evidence of agent learning | 3 |
| ai-for-slow-pc | Systems profiling experience; separate inference benchmark from RL results | supporting |
## First experiment: real-time learning under latency
Start with the existing fork's documented sim-only mode; inspect upstream revision, dependency/license requirements, allowed game assets, and baseline. No physical hardware purchase assumed. First reproduce one game on fixed configuration and seeds. Next compare synchronous and asynchronous simulation where the environment advances independently of agent deliberation. Inject controlled observation/action delay and jitter; log observation timestamp, action issuance, effect when observable, reward, episode, wall-time, update count, CPU/GPU and memory. Compare baseline and proposed deadline-aware policy with equal observations/actions or report differences, matched hardware, multiple seeds, confidence intervals. Separate environment frames, wall-clock learning and update budget. Do not use privileged state as agent input; independent evaluation may use it if explicitly labeled. Freeze evaluation protocol and report negative results. Test unseen latency conditions and retention/transfer across games later. Physical verification only with authorized hardware, after simulation results; never present simulated outcomes as real-world results.
## Deliverables
1. Pinned upstream baseline and reproduction script, raw logs, hardware/software manifest.
2. One minimal latency-aware modification with diff and attribution.
3. Results table/plots, independent test, limitations, negative cases.
4. Short English research note and demo; then consider professional outreach. No claim that Keen needs this exact method or is hiring. Internal roadmap and latest unpublished progress unknown.
## Success
A reproducible comparison answering whether the change improves reward/learning per wall-clock time at comparable conditions, without hiding failures or worsening required constraints. No need to claim AGI or scientific novelty. Verify prior art (asynchronous RL, delayed MDPs, real-time RL, continual learning) before novelty claims.

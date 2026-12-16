# AI Technical Lead — development coordinator

Research snapshot: 2026-12-16. Candidate profile, not validated production capability.

## Role
Owns requirements, task decomposition, selection of Python/C workers, dependency graph, interface contracts, acceptance criteria, bounded repair and escalation. Does not need to generate every implementation. It must understand enough to detect semantic errors and interpret independent evidence. This generative delegation belongs to Advisor under the existing AGI tier policy, not Assist.

## Progressive candidates
| Candidate / source | Parameters | Estimated Q4 | Proposed level | Potential advantage | Limitation |
|---|---:|---:|---|---|---|
| [FunctionGemma](https://ai.google.dev/gemma/docs/functiongemma) | 270M | 180 MB | L0 router | Small function-selection component | Not a full technical lead; needs deterministic workflow or stronger planner |
| [Mini-Agent V2](https://huggingface.co/F-A-I-L/mini-agent-v2) | 1.5B (verify) | 1 GB | L1 tool coordinator | Compact tool-use candidate | Community model; planning and availability unverified |
| [Nanbeige 4.1](https://huggingface.co/FastFlowLM/Nanbeige4.1-3B-NPU2) | 3B | 2 GB | L2 planner | Multi-step reasoning candidate | NPU-specific artifact may not suit CUDA; not a dedicated lead |
| [OCC-4B](https://huggingface.co/occ-ai/OCC-4B) | 4B | 2.5 GB | L2 agent | Agent workflow candidate | Long-horizon reliability unverified |
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | 4B | 2.5 GB | L2 practical lead | General reasoning/planning baseline | Not exclusively management-trained; may miss complex technical issues |
| [Nemotron 3.5 Bolt E4B](https://build.nvidia.com/nvidia/nemotron-3.5-bolt-e4b/modelcard) | 8B / 4B effective (verify) | 4–5 GB | L3 agent lead | Tool-use candidate | Larger memory footprint; verify architecture and local runtime support |

No measured throughput is available for this role on the target hardware; do not infer speed from parameter count. Earlier discussion reported NVIDIA changing-state tool-use scores Qwen3.5 4B 69.5%, Bolt E4B 68.8%, Gemma 4 E4B 65.4%, Nemotron 3 Nano 4B 57.9%; not reverified and not team-lead scores. Start with Qwen3.5-4B vs Bolt if compatible; FunctionGemma as routing-only baseline. Do not rank the untested candidates by intelligence.

## Workflow and acceptance
1. Receive goal and constraints; clarify ambiguous requirements when necessary.
2. Define acceptance tests independently of worker output; freeze interface and dependency contracts.
3. Choose worker by verified skills and available resources; dispatch independent jobs concurrently.
4. Collect patches and evidence, run sandboxed tests and review semantics, integration, security and performance.
5. On failure return precise diagnostics; cap retries and escalate unresolved tasks to stronger Advisor or human.
6. Accept only if required tests pass and known limitations are disclosed; save verified experience.

External memory: [methodology repository](https://github.com/denis-linux/methodology), project docs, skill registry, task history, prior fixes. Deterministic scheduler handles dependency graph, permissions, timeouts and test execution. Test 50 held-out mixed-language projects, including incorrect-but-compiling worker output, conflicting requirements, dependency failures and unavailable workers. Metrics: correct routing, specification coverage, false acceptance, integration pass rate, cost and end-to-end latency. Compare same workers with scripted orchestration, small lead and stronger Advisor. A full team lead must pass the complete workflow, not merely a function-call test.

## Selection policy
Progressive levels are proposed resource/capability tiers, not measured seniority or a ranking of intelligence. Use the smallest model that passes the independent acceptance test; escalate on failure or uncertainty, not just parameter count. Record exact revision, license, format, prompt, context, quantization, first-pass and final correctness, latency, generation tok/s, peak RAM/VRAM, energy and repair attempts. Compare at matched quality on held-out tasks. Estimates below are inherited from the earlier research, not measured averages; mobile throughput is unknown. Q4 is estimated weight storage only, not runtime memory. Model availability, claimed training details and format support have not been independently rechecked in this archival update. Community models require model-card and license review. Base completion models may require a completion prompt; fine-tuned general models are not exclusively single-language pretrained. Use sandboxed tools, independent tests, bounded retries and no secrets.

Related: [Python worker](PYTHON-DEVELOPER.md), [C worker](C-DEVELOPER.md), [PUA](../PROFESSIONAL-UNIT-ARCHITECTURE.md).

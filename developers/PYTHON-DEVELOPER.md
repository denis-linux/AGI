# Python Developer — specialized AI worker

Research snapshot: 2026-12-16. Candidate profile, not validated production capability.

## Role
Receives a precise task from the technical lead, creates Python code and returns a patch, assumptions, dependencies and test evidence. External experience: Python docs, approved library versions, validated scripts and error/fix records. No autonomous production execution.

## Candidate inventory

| Model / source | Parameters | FP16 weights | Estimated Q4 weights | Estimated RTX 3050 generation tok/s | Focus |
|---|---:|---:|---:|---:|---|
| [PyCodeGPT](https://github.com/microsoft/PyCodeGPT) | 110M | 220 MB | 65 MB | 100–300 | Python generation |
| [CodeParrot Small](https://huggingface.co/codeparrot/codeparrot-small) | 110M | 220 MB | 65 MB | 100–300 | Python GitHub code |
| [TinyStarCoderPy](https://huggingface.co/bigcode/tiny_starcoder_py) | 164M | 328 MB | 100 MB | 100–250 | Python code; reported 100B tokens |
| [TinyCode Python Instruct](https://huggingface.co/Kuantum-ai1/TinyCode1.3-164M-Python-Instruct) | 164M | 328 MB | 100 MB | 100–250 | Python instruction following |
| [Rhea-Coder](https://huggingface.co/roskosmos19/Rhea-Coder-0.5B) | 500M | 1 GB | 350 MB | 100–200 | Python-focused fine-tune candidate |
| [CodeParrot](https://huggingface.co/codeparrot/codeparrot) | 1.5B | 3 GB | 0.9 GB | 70–130 | Python GitHub code |
| [Qwen Python Distill](https://huggingface.co/h0ney-badger/qwen2.5-coder-1.5b-python-distill) | 1.5B | 3 GB | 941 MB | 70–130 | Python distillation |
| [Qwen Python OCI LoRA](https://huggingface.co/2003Rohansinha/Qwen2.5-Coder-1.5B-Python-OCI-LoRA) | 1.5B base | 3 GB merged | ~1 GB merged | 70–130 | Python fine-tune; reported 10K tested examples |
| [CodeLlama Python 7B](https://huggingface.co/codellama/CodeLlama-7b-Python-hf) | 7B | 14 GB | 4.2 GB | 30–50 | Python continued pretraining |
| [WizardCoder Python 7B GPTQ](https://huggingface.co/TheBloke/WizardCoder-Python-7B-V1.0-GPTQ) | 7B | 14 GB | 4.2 GB | 30–50 | Python coding instructions |
| [CodeLlama Python 13B](https://huggingface.co/codellama/CodeLlama-13b-Python-hf) | 13B | 26 GB | 7.8 GB | 5–15 hybrid | Python continued pretraining |
| [WizardCoder Python 34B](https://huggingface.co/WizardLMTeam/WizardCoder-Python-34B-V1.0) | 34B | 68 GB | 20 GB | 1–4 hybrid | Python coding instructions |


## Progressive selection and trade-offs
| Candidate | Proposed level | Potential advantage | Limitation / risk |
|---|---|---|---|
| PyCodeGPT | L0 completion | Very small Python-focused model | Old, limited context/reasoning; not necessarily instruction-tuned |
| CodeParrot Small | L0 completion | Tiny Python autocomplete baseline | Weak complex specifications; completion only |
| TinyStarCoderPy | L0 completion | Python-focused corpus, compact | Instruction adherence and multi-file tasks uncertain |
| TinyCode Python Instruct | L1 instruction | Compact natural-language task candidate | Community fine-tune; correctness and availability need verification |
| Rhea-Coder | L1 edge | More capacity than 164M candidates | Training provenance and quality unknown |
| CodeParrot | L1 completion | Larger Python-only completion baseline | Older architecture; not a modern agent |
| Qwen Python Distill | L2 practical | Modern compact base and language adaptation | Distillation quality and runtime format need verification |
| Qwen Python OCI LoRA | L2 practical | Test-oriented training claim | Adapter may require base and merge; not proven superior |
| CodeLlama Python 7B | L3 escalation | Extensive Python continued pretraining | Base completion, older model, larger footprint |
| WizardCoder Python 7B | L3 escalation | Instruction-oriented Python candidate | Older model; GPTQ runtime constraints |
| CodeLlama Python 13B | L4 host | More capacity for complex completion | Hybrid memory/latency; not guaranteed better |
| WizardCoder Python 34B | L4 host | Larger instruction candidate | High RAM and latency, no measured benefit here |

Initial experiment: TinyCode vs Qwen Python Distill vs WizardCoder 7B, with CodeParrot as completion baseline. Compare real automation scripts, file parsing, APIs, subprocess handling, dependency errors and edge cases. Verify using py_compile, Ruff, pytest, optional mypy; do not treat lint or compilation as correctness. Escalate from compact instruction worker to larger model if hidden tests fail after bounded repair.

## Selection policy
Progressive levels are proposed resource/capability tiers, not measured seniority or a ranking of intelligence. Use the smallest model that passes the independent acceptance test; escalate on failure or uncertainty, not just parameter count. Record exact revision, license, format, prompt, context, quantization, first-pass and final correctness, latency, generation tok/s, peak RAM/VRAM, energy and repair attempts. Compare at matched quality on held-out tasks. Estimates below are inherited from the earlier research, not measured averages; mobile throughput is unknown. Q4 is estimated weight storage only, not runtime memory. Model availability, claimed training details and format support have not been independently rechecked in this archival update. Community models require model-card and license review. Base completion models may require a completion prompt; fine-tuned general models are not exclusively single-language pretrained. Use sandboxed tools, independent tests, bounded retries and no secrets.

Related: [team lead](TEAM-LEAD.md), [original catalog](../NARROWLY-SPECIALIZED-AI-MODELS.md).

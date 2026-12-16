# Existing Narrowly Specialized AI Models — Python and C Specialists

**Research snapshot:** 2026-12-16. **Status:** candidate catalog; no local benchmarks performed. Initial scope: single-language programming workers for AGI / RHIA / PUA. This preserves the preceding conversation's candidate research, not a newly independently verified market survey.

## Objective

Find existing compact models specialized in one programming language rather than general-purpose coding assistants. Deploy independently on PCs or mobile devices, with external documentation, verified skills, tools and independent tests. Use the existing Advisor delegation policy; this catalog does not change the canonical tiers.

## Python specialists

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

## C specialists

| Model / source | Parameters | FP16 weights | Estimated Q4 weights | Estimated RTX 3050 generation tok/s | Focus |
|---|---:|---:|---:|---:|---|
| [AnveshAI Ritchie](https://huggingface.co/AnveshAI/AnveshAI-Ritchie-0.1B) | 100.7M | 201 MB | 60 MB | 100–300 | C-only training claimed in earlier research; verify card |
| [Qwen3-4B-C-Coder-SFT](https://huggingface.co/harshpreet931/Qwen3-4B-C-Coder-SFT-v1) | 4B | 8 GB | 2.5 GB | 45–80 | C-focused SFT; reported ~23K examples |
| [CodeLlama MISRA-C](https://huggingface.co/Utkarsh524/codellama_misra-c_finetuned_full_model_1) | 7B (verify) | 14 GB | 4.2 GB | 30–50 | MISRA C compliance/correction; not general C development |

## Interpretation and limitations

- All speeds above are **unmeasured speculative ranges from the preceding conversation**, not observed means, guarantees or a reliable ranking. Hardware: Xeon E5-2697 v4, 64 GB RAM, RTX 3050 8 GB. Runtime, context, quantization, kernel support, batching and offload determine actual speeds. Mobile speed is unknown.
- FP16 is calculated at two bytes per parameter; Q4 is an approximate weight footprint, not total memory or verified downloadable file size. Include runtime buffers, context/KV cache, OS and quantization overhead.
- The links and community model claims are carried forward from the conversation; verify availability, architecture, license, dataset, base model, chat template and model card before use. No new external verification was performed for this archival update. GGUF availability is not established; LoRA may require its base model and merging; GPTQ is not GGUF.
- Language-focused pretraining, continued pretraining and fine-tuning are different. A fine-tuned general model is not exclusively trained on one language. Base completion models may not follow natural-language instructions. No candidate is proven error-free or strongest on practical tasks.
- CodeLlama Python was reported to have an additional 100B predominantly Python tokens. C-Coder author figures from the prior discussion: CEval-priv (161 tasks) compilation 41% → 80%; fully correct 36.6% → 59%; McEval-C 52% → 48%. Treat these as unverified author-reported figures, not independent results; confirm model card and evaluation protocol.

## Initial shortlist

| Role | Minimal candidate | Larger candidate |
|---|---|---|
| Python worker | TinyCode Python Instruct 164M (~100 MB Q4) | Qwen Python Distill 1.5B (~941 MB Q4) |
| C worker | Ritchie 0.1B (~60 MB Q4) | Qwen3 C-Coder 4B (~2.5 GB Q4) |

These are candidates for experiments, not production recommendations. Check mobile runtime compatibility and instruction adherence first.

## Integration architecture

```mermaid
flowchart TD
 A[Advisor coordinator] --> P[Python specialist]
 A --> C[C specialist]
 P <--> M[Python documentation and verified experience]
 C <--> N[C documentation and verified experience]
 P --> V[Isolated independent verifier]
 C --> V
 V -->|Failure diagnostics| P
 V -->|Failure diagnostics| C
 V -->|Accepted result| A
```

Workers can reside on independent hosts. Dispatch independent jobs concurrently, respect dependencies and budgets. External memory provides knowledge, not guaranteed reasoning competence. Use verified executable skills before inference where applicable. Python validation: syntax, Ruff, pytest, optional mypy. C validation: compiler warnings, unit tests, sanitizers, static analysis, C11 compatibility. Use isolated execution, no secrets, least privilege and bounded retries.

## Benchmark protocol

1. Confirm model card, exact revision, license and download format; distinguish base completion from instruct models.
2. Select 100 held-out practical tasks per language; include ordinary Linux automation for Python and C11 systems programming, memory safety and optimization for C. Use independent hidden tests.
3. Run each candidate under comparable prompt, context, sampling, output limit and quantization settings, with and without external memory and bounded repair.
4. Record first-pass correctness, compile/syntax success, final test pass rate, regression rate, prompt processing tok/s, generation tok/s, time to first token, end-to-end latency, peak RSS/VRAM, energy and model size.
5. Measure repeated runs on RTX 3050, CPU and representative phones; record hardware/runtime/version, median and variability. Compare against a stronger multilingual coder at matched quality.
6. Select the smallest specialist meeting the required correctness and latency thresholds. Register verified capabilities and fallback/escalation rules in PUA.

Related: [Professional Unit Architecture](PROFESSIONAL-UNIT-ARCHITECTURE.md), [Functional Neuroprocessor Architecture](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md), [Neuroprocessor Skills](NEUROPROCESSOR-SKILLS.md).

## Result

15 candidate entries: 12 Python and 3 C. The catalog is a starting point for selecting independent narrow-purpose AI workers, not proof that every listed model works on every device. Local performance and quality remain to be measured.

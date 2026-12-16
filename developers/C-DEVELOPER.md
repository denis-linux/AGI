# C Developer — specialized AI worker

Research snapshot: 2026-12-16. Candidate profile, not validated production capability.

## Role
Create C11 systems code, libraries, memory-safe interfaces and performance optimizations under explicit hardware/compiler constraints. Return source patch, build instructions, assumptions and test evidence. External memory: C standard references, Linux APIs, compiler docs and verified optimization patterns.

## Candidate inventory

| Model / source | Parameters | FP16 weights | Estimated Q4 weights | Estimated RTX 3050 generation tok/s | Focus |
|---|---:|---:|---:|---:|---|
| [AnveshAI Ritchie](https://huggingface.co/AnveshAI/AnveshAI-Ritchie-0.1B) | 100.7M | 201 MB | 60 MB | 100–300 | C-only training claimed in earlier research; verify card |
| [Qwen3-4B-C-Coder-SFT](https://huggingface.co/harshpreet931/Qwen3-4B-C-Coder-SFT-v1) | 4B | 8 GB | 2.5 GB | 45–80 | C-focused SFT; reported ~23K examples |
| [CodeLlama MISRA-C](https://huggingface.co/Utkarsh524/codellama_misra-c_finetuned_full_model_1) | 7B (verify) | 14 GB | 4.2 GB | 30–50 | MISRA C compliance/correction; not general C development |


## Progressive selection and trade-offs
| Candidate | Proposed level | Potential advantage | Limitation / risk |
|---|---|---|---|
| Ritchie 0.1B | L0 completion | Extremely small C-focused candidate, suitable for edge experiments | Likely limited reasoning; C-only training claim and instruction support unverified |
| Qwen3 C-Coder 4B | L2 practical | C-focused supervised adaptation of a modern base; more capacity | General base, not exclusive C training; benchmark trade-offs; no local validation |
| CodeLlama MISRA-C | Specialist compliance | Targeted standard-oriented correction | Narrower than general C development; exact size, license and task performance need checking |

Earlier research recorded author-reported C-Coder CEval-priv (161 tasks): compilation 41%→80%, fully correct 36.6%→59%, McEval-C 52%→48%. These are carried-forward, unverified figures, not independent evidence. Compilation is not correctness. Start with Ritchie and Qwen3 C-Coder, then test MISRA separately only for compliance. Test pointers, allocation, overflow, error handling, file I/O, concurrency, C11 portability and AVX2 optimization where appropriate. Use GCC/Clang, -Wall -Wextra, hidden tests, ASan/UBSan and static analysis; compare performance only after correctness. Avoid claiming MISRA certification. If no C specialist passes, escalate to Advisor or a stronger explicitly labeled general coder baseline.

## Selection policy
Progressive levels are proposed resource/capability tiers, not measured seniority or a ranking of intelligence. Use the smallest model that passes the independent acceptance test; escalate on failure or uncertainty, not just parameter count. Record exact revision, license, format, prompt, context, quantization, first-pass and final correctness, latency, generation tok/s, peak RAM/VRAM, energy and repair attempts. Compare at matched quality on held-out tasks. Estimates below are inherited from the earlier research, not measured averages; mobile throughput is unknown. Q4 is estimated weight storage only, not runtime memory. Model availability, claimed training details and format support have not been independently rechecked in this archival update. Community models require model-card and license review. Base completion models may require a completion prompt; fine-tuned general models are not exclusively single-language pretrained. Use sandboxed tools, independent tests, bounded retries and no secrets.

Related: [team lead](TEAM-LEAD.md), [original catalog](../NARROWLY-SPECIALIZED-AI-MODELS.md).

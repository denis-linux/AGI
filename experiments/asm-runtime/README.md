# llm.asm — experimental NeuroProcessor runtime

Status: candidate for research, not an adopted AGI component. First CPU benchmark completed; see Results.

Upstream: [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm).

## Purpose / Цель

Investigate whether specialized assembly inference and training can reduce compute costs of RHIA without sacrificing useful task quality. We will determine its role only after measurements; do not replace llama.cpp or change the canonical Mini-AI → Assist → Advisor hierarchy.

Исследуем низкоуровневый движок инференса и обучения как возможный компонент NeuroProcessor. Роль выбираем после сравнительных экспериментов, а не заранее.

| Candidate | Possible benefit | Validation |
|---|---|---|
| CPU inference | Lower latency and CPU cost | Same Qwen3-0.6B Q8_0 vs llama.cpp |
| GPU inference | Faster Mini-AI or specialist | RTX 3050 compatibility, matched weights and quality |
| Mini-GPT trainer | Fast specialized learning | Same architecture, data, precision, optimizer and loss vs PyTorch |
| Learned router | Reuse verified skills with fewer LLM calls | Compare against rules, semantic retrieval and small LLM; measure false routing and retention |
| Native tool execution | Lower tool startup overhead | Compare against existing sandboxed tools; verify permissions and isolation |
| Bare metal / eBPF | Research into overhead and system perception | Isolated VM / read-only experiments, never production kernel first |

## Experiment 01 — CPU benchmark

Target: Xeon E5-2697 v4, 18 cores / 36 threads, AVX2/FMA, 64 GB RAM. Qwen3-0.6B Q8_0, same source weights, threads 1/4/8/18/36, three repetitions, 34-token prefill and 64-token decode. Upstream conversion and benchmark harness are used. Compare prefill and decode separately; verify actual token counts and any differences in batch or decode state. Record revisions, hashes, logs and hardware. Report failures rather than invent results.

```bash
sudo apt install -y git curl nasm binutils make python3 python3-venv ca-certificates
curl -fL https://raw.githubusercontent.com/denis-linux/AGI/main/experiments/asm-runtime/bench-cpu.sh -o bench-cpu.sh
bash bench-cpu.sh
```

[Installer and benchmark script](bench-cpu.sh). Results: `~/.cache/agi-asm-bench/results/`. Send report.json and run.log for analysis. Script installs into a user cache, does not upload data or modify drivers/kernel. Existing checkout is reused. End-to-end execution has not yet been validated on the target server; upstream interfaces and downloads may change.

## Decision gate

- First require correct outputs and comparable workloads; speed alone is insufficient.
- Measure median and variability of prefill/decode, then peak RAM, energy and end-to-end task latency in follow-up tests.
- Test GPU only after establishing supported GPU architecture and VRAM requirements.
- Test routing on held-out requests with escalation on uncertainty; measure task success, unsafe/incorrect routing and forgetting after sequential training.
- Adopt only for workloads with demonstrated benefit; keep llama.cpp fallback. No bare-metal deployment or automatic tool execution on production systems.

## Results / Результаты

[Experiment 01 results — 2026-12-15](results-2026-12-15.md): best observed decode +3.17% at 4 vs 8 configured threads; slower prefill. Exploratory result; parallel workload and quality validation pending.


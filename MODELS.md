# Model and organ catalog / Каталог мозгов и исполнительных органов

Candidate open-weight models, not a current leaderboard. Training descriptions are broad documented model-family characteristics, not claims that a model was trained specifically for our proposed role. Links point to model cards; detailed training corpus and role performance require verification.

| Role / Роль | Candidate and original specialization | Proposed role-specific training | Organs / tools |
|---|---|---|---|
| Strategist / Стратег | [Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B), general multilingual instruction and reasoning | decision quality, uncertainty, priorities, stopping | goal graph, decision history, OR-Tools, risk constraints, budget monitor |
| Researcher / Исследователь | [DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B), distilled reasoning | evidence assessment, falsifiable hypotheses, experiment design | OpenAlex, Crossref, arXiv, PyMuPDF, BM25, BGE-M3, SciPy |
| Architect / Архитектор | [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B), general instruction/reasoning | dependency planning, decomposition, interfaces | DAG, NetworkX, OR-Tools, queue, JSON Schema |
| Programmer / Программист | [Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct), code generation, understanding and repair | C/Linux, test-driven repair, profiling | Tree-sitter, Git, GCC/Clang, GDB, ASan, pytest, perf/ftrace |
| Mathematician / Математик | [Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct), mathematical reasoning and tool-integrated reasoning | selecting formal methods, proofs, numerical error | SymPy, NumPy, SciPy, Lean, Z3 |
| Analyst / Аналитик | [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B), general instruction/reasoning | data interpretation, statistical validity | DuckDB, Polars, SciPy, Matplotlib |
| Forecaster / Прогнозист | [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B), general language model, not a trained forecaster | model selection, temporal validation | Chronos, ARIMA, CatBoost, NGRC, reservoir computing |
| Critic / Контролёр | Qwen3-4B or independent reasoning model | detecting real errors, calibrated abstention | independent tests, schema validation, static analysis, reference data |
| Communicator / Коммуникатор | [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) or 1.7B, general language/instructions | faithful verbalization, style and format | templates, Markdown, HTML, TTS/STT |
| Router / Диспетчер | Qwen3-0.6B or classifier, no LLM by default | routing accuracy and cost-sensitive escalation | rules, fastText, embeddings, contextual bandit |
| Memory / Память | no generative LLM required; [BGE-M3](https://huggingface.co/BAAI/bge-m3) retrieval encoder | retrieval relevance, skill applicability | SQLite, BM25, FAISS, versioned skill registry |

## Recursive decomposition / Декомпозиция

- Strategist: goal manager → alternative evaluator → decision controller. Deterministic constraint checking and scoring when criteria are known; model handles ambiguous tradeoffs.
- Researcher: search planner → retrieval engines → document parser → evidence extractor → hypothesis generator → experiment designer → independent critic. Retrieval and parsing are tools, not expensive LLM calls.
- Architect: requirement interpreter → decomposition controller → dependency solver → resource scheduler → acceptance-test designer. DAG validation and scheduling are algorithmic.
- Programmer: design controller → code generator → compiler → debugger → test runner → profiler → patch verifier. Reuse existing code before generation.
- Mathematician: formalization controller → symbolic/numerical solver → proof checker. LLM proposes formalization; tools compute or verify.
- Analyst: query planner → SQL engine → statistical engine → chart generator → interpretation controller.
- Forecaster: data validator → feature pipeline → candidate predictors → rolling-origin backtest → selector → uncertainty estimator. Never use future data during training or selection.
- Critic: requirement extractor → deterministic validators → independent semantic reviewer → escalation. A model's confidence is not proof.
- Communicator: fact-preserving handoff → template or small model → exact-value checker → output renderer.
- Memory: indexing → retrieval → applicability check → approved execution → candidate skill validation → versioning. Semantic similarity alone never authorizes execution.

## Training and evaluation

Start with pretrained weights and prompts, then collect verified role-specific traces. Train only when a measured failure warrants it. Strategy: decision regret and task success; research: source accuracy and hypothesis testability; architecture: feasible plans and execution cost; code: independent tests; mathematics: formal/reference correctness; analysis: factual and statistical validity; forecast: held-out temporal error; critic: false positive/negative rates; communication: factual fidelity; router: cost per successful task. Avoid leakage, keep independent evaluation and measure regression after fine-tuning.

## Resource policy

Ideal 4-bit weight storage is 0.5 GB per billion parameters, excluding quantization metadata, KV cache, runtime buffers and OS. Do not keep every candidate loaded by default. Share weights across roles where useful; separate contexts and permissions. Benchmark cold/warm loading and CPU-only performance. No claim that these model sizes are optimal.

## Назначение ролей
| Роль | Зачем | Вход | Выход |
|---|---|---|---|
| Стратег | выбирать направление при конкурирующих целях | цели, альтернативы, ограничения | решение и критерии пересмотра |
| Исследователь | устранять пробелы в знаниях | вопрос, источники, наблюдения | гипотезы и доказательства |
| Архитектор | превращать намерение в выполнимый план | цель, ресурсы, ограничения | граф задач и контракты |
| Программист | создавать отсутствующие исполняемые способности | требования, код, тесты | проверенный патч |
| Математик | формализовать отношения и получать проверяемые выводы | условия, переменные | формулы, решения, доказательства |
| Аналитик | извлекать смысл из наблюдений | данные, вопрос | выводы с ограничениями |
| Прогнозист | оценивать неизвестные будущие состояния | история, горизонт | прогноз и неопределённость |
| Контролёр | не допускать принятия ошибочных результатов | результат, критерии | вердикт и дефекты |
| Коммуникатор | передавать смысл без повторного решения задачи | факты, аудитория | понятное сообщение |
| Память и обучение | не повторять уже освоенную работу | опыт, запрос | знания и проверенные навыки |
| Восприятие | получать сведения о внешней среде | сигналы, документы | структурированные наблюдения |
| Диспетчер | выбирать достаточного исполнителя | задача, реестр, бюджет | маршрут исполнения |

Подробные назначения помощников и фундаментальных операций: [Архитектура.md](Архитектура.md). Модель — кандидат реализации, а не определение способности.

## Response Generator / Отвечатор
Qwen3-0.6B/1.7B: general language generation and instruction following; proposed adaptation for faithful verbalization. Qwen3-4B for harder cases. Purpose: offload prose from specialist models. Input: verified facts, conclusions, evidence and limitations. Output: faithful user-facing response. Tools: templates, formatters, fact checks. See [Архитектура.md](Архитектура.md). No measured savings yet.

## Локальный вниматель / Local attention controller
[Вниматель.md](Вниматель.md) — обязательная функция каждого организма и помощника: строгий выбор фокуса, контекста и приоритетов. Реализация правилами или специализированной моделью; отдельная LLM не обязательна.

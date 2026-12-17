# Research portfolio and outreach — John Carmack & Elon Musk
Автор: Денис Коновалов. 17.12.2026. План профессионального позиционирования и технического знакомства. Первоначальные черновики писем; далее автор сообщил об отправке видео.

## Цель
Показать себя как Linux systems engineer / independent AI researcher, способного превращать гипотезы в проверяемые архитектуры и инженерные эксперименты. Целевые роли: AI Research Engineer, AI Systems Engineer, R&D Systems Architect. Архитектурный уровень и научная новизна требуют подтверждения, не выдавать желаемую должность за текущую.

## Что уже можно показать
| Материал | Что демонстрирует | Статус |
|---|---|---|
| [FNA](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md) | Постоянная функция LLM, динамическая рабочая память KEEP/EVICT/LOAD, независимый контроллер | Спецификация |
| [AU](AUTONOMOUS-UNIT.md) | Автономные юниты с локальной памятью | Спецификация |
| [CCS](CYCLIC-CONTEXT-SWITCHING.md) | Смена опыта без обязательного изменения весов | Спецификация |
| [HDI](HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md) | Распределение независимых задач по возможностям телефонов, ноутбуков, серверов и GPU | Спецификация |
| [RPA](REMOTE-PERSONAL-ASSISTANTS.md) | Внешний координатор и ограниченные локальные исполнители | Спецификация |
| [GOD-AGI architecture](GOD-AGI/architecture.md) | Bidirectional Goal–Capability Matching, поиск практических применений | Спецификация |
| [NDE](GOD-AGI/need-discovery-engine.md) | Automated Need Discovery | Спецификация |
| [AIE](https://github.com/denis-linux/methodology/blob/main/autonomous-invention-engine.md) | Автоматическое изобретательство с экспериментальным отбором | Спецификация |
| [ai-for-slow-pc](https://github.com/denis-linux/ai-for-slow-pc) | Linux, llama.cpp, CPU/GPU inference, установщики | Код и предварительные измерения |
| [ULD](https://github.com/denis-linux/Universal-Language-Decoder-ULD-) | Сопоставление структур неизвестных данных | Стартовый код, запуск не подтверждён |

По README ai-for-slow-pc: GPT-OSS-20B MXFP4 на Xeon E5-2697 v4 + RTX 3050 8 GiB: CPU-only 11.4 tok/s, hybrid 30.1 tok/s (около 2.64x). Это индивидуальные короткие тесты, не строгий benchmark, не новый kernel и не доказательство улучшения качества. Перед отправкой перепроверить актуальные данные и доступность ссылок.

## John Carmack — пакет
Тематическая гипотеза: эффективные архитектуры интеллекта, обучение на опыте, рабочая память, локальное исполнение. Основная ссылка FNA; дополнительные AU и ai-for-slow-pc. Не утверждать, что адресат заинтересован или что это решает AGI.
Эксперимент для усиления: одна и та же LLM, фиксированный набор задач, сравнить полный диалог, прямой retrieval, динамическую замену контекста; измерять точность, recall критических фактов, токены, latency, RAM. Для обучения навыкам отдельно проверить перенос на новые задачи без изменения весов.

### Draft — John Carmack
Subject: Research proposal: functional LLMs and dynamic working memory

Hello John,

I'm Denis Konovalov, a Linux systems engineer and independent AI researcher. I'm exploring whether a fixed functional LLM with dynamically selected working memory can solve tasks more efficiently than retaining the entire conversation.

My proposed architecture separates the reasoning function from context management and uses independently verified tools and experience.

Research specification:
https://github.com/denis-linux/AGI/blob/main/FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md

Practical inference work:
https://github.com/denis-linux/ai-for-slow-pc

The architecture is a proposal, not a demonstrated AGI system. I'm preparing controlled comparisons of accuracy, context cost and latency.

I'd value your technical feedback and would be interested in research engineering opportunities aligned with this work.

Best regards,
Denis Konovalov

## Elon Musk / xAI — пакет
Тематическая гипотеза: эффективный inference, распределение задач по разнородным устройствам, автоматизация исследований. Основные ссылки ai-for-slow-pc и HDI; AIE как дополнительная исследовательская концепция.
Эксперимент для усиления: телефон + ноутбук + сервер, разрешённые функции, фиксированный DAG задач. Сравнить local-only, sequential remote, parallel heterogeneous и routing без профилей. Измерить качество, p50/p95, throughput, energy, bytes/task, отказы и стоимость. Отдельно воспроизвести inference benchmark с закреплёнными ревизиями и одинаковыми промптами.

### Draft — Elon Musk / xAI
Subject: AI systems research: efficient inference and heterogeneous task execution

Hello,

I'm Denis Konovalov, a Linux systems engineer working on resource-efficient AI systems. On my Xeon E5-2697 v4 and RTX 3050 8 GiB setup, preliminary short-prompt tests of GPT-OSS-20B showed 11.4 tokens/s on CPU and 30.1 tokens/s with hybrid offloading.

My current research proposal explores capability-aware execution of independent tasks across phones, laptops, servers and GPU-equipped computers, using small local models or deterministic tools.

Implementation scripts and preliminary measurements:
https://github.com/denis-linux/ai-for-slow-pc

Architecture proposal:
https://github.com/denis-linux/AGI/blob/main/HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md

The distributed architecture is not yet implemented. I'd be interested in contributing to AI systems engineering and experimental research at xAI.

Best regards,
Denis Konovalov

## GOD-AGI: как представлять профессионально
Использовать технические названия: Bidirectional Goal–Capability Matching, Automated Need Discovery, Tool-to-Outcome Forecasting, Automated Scientific Discovery. Не заявлять сверхъестественные способности, чтение мыслей, гарантированное предсказание или существование AGI. Отдельно проверить новизну относительно goal recognition, planning, tool selection и automated research. Сравнить с простым LLM baseline на размеченных парах потребность–инструмент, измерять precision/recall, полезность и стоимость. Не включать философские рассуждения в первое сообщение.

## План подготовки портфолио
1. Сейчас: выбрать по 2–3 ссылки для адресата, краткое сообщение, LinkedIn/GitHub. Проверить публичность, отсутствие секретов и корпоративных данных; не отправлять внутренний эксплуатационный справочник ai-research-lab.
2. Создать англоязычный research-portfolio либо landing page: проблема → prior art → вклад → код → тест → результат → ограничения. Отдельно указать личный вклад и использование AI-assisted разработки/upstream.
3. Воспроизвести inference с фиксированной версией модели, backend, настройками, одинаковым workload, повторениями и сырыми логами.
4. Реализовать FNA MVP; провести ablation и тесты на отложенных задачах.
5. Реализовать HDI MVP на трёх устройствах; продемонстрировать параллельность, отказоустойчивость и разрешения.
6. После этого выбрать один пилот AIE или GOD-AGI; проверить полезность на независимых задачах.
7. Подготовить короткую англоязычную техническую записку, архитектурную схему, воспроизводимые команды, видео демонстрации 60–120 секунд, график результатов и ограничения. Не публиковать придуманные цифры.
8. Проверить актуальные официальные каналы связи и найма непосредственно перед обращением; использовать публичные профессиональные каналы, не искать личные контакты. Не отправлять массово, не обещать ответа. Отправлять только после проверки адресата и согласования человеком. Один вежливый follow-up при необходимости.

## Критерий готовности
Письмо можно отправить уже сейчас как запрос технической обратной связи, честно указав статус проекта. Для заявки с сильным доказательством профессионализма нужны воспроизводимые измерения, собственный вклад и хотя бы один рабочий архитектурный прототип. Наличие вакансий, каналов связи и заинтересованности адресатов здесь не проверено. На момент первоначальной записи контакт не осуществлялся; актуальный статус ниже.


## Расширенная стратегия выбора работодателя — 17.12.2026
Статус контактов: по сообщению автора, видео уже отправлены Джону Кармаку и Илону Маску; ответ пока не получен. Канал и дата отправки не подтверждены. Один вежливый follow-up через 7–14 дней от фактической отправки, если нет ответа. Другие обращения не осуществлялись.
Приватные условия автора (точный уровень английского, место проживания, доход, персональные обстоятельства) не публикуются в открытом репозитории; ниже общая стратегия для кандидата, рассматривающего удалённую работу из РФ.

### 16 кандидатов и пакеты
| Компания | Публичный канал | Пакет/роль |
|---|---|---|
| Sakana AI | https://sakana.ai/careers/ | AIE, алгоритмы, Research Engineer |
| Letta | https://www.letta.com/join-us/ | FNA, CCS, memory research |
| EXO Labs | https://team.exolabs.net/ ; https://github.com/exo-explore/exo | HDI, distributed systems |
| Hugging Face/GGML | https://apply.workable.com/huggingface/ ; https://github.com/ggml-org/llama.cpp | inference, AVX2, C/C++, open-source |
| Edison Scientific/FutureHouse | https://www.futurehouse.org/ | AIE, practical idea generation |
| Keen Technologies | публичный профессиональный канал Кармака, уточнить | FNA, AU, continual learning |
| xAI | https://x.ai/careers | inference, HDI |
| NVIDIA | https://www.nvidia.com/en-us/about-nvidia/careers/ | inference performance, agent-driven optimization |
| Intel | https://jobs.intel.com/ | CPU, OpenVINO, quantization |
| Apple | https://jobs.apple.com/ | edge inference, MDI |
| Google DeepMind | https://deepmind.google/careers/ | algorithm discovery, AIE |
| Mistral AI | https://mistral.ai/careers | inference systems |
| Cerebras | https://www.cerebras.ai/open-positions | runtime, systems |
| Yandex Research | https://research.yandex.com/join ; https://yandex.ru/jobs/vacancies?work_modes=remote | AI systems research |
| SberAI | https://developers.sber.ru/ | R&D, internal mobility if applicable |
| T-Bank | https://www.tbank.ru/career/ | applied ML systems, research engineering |

People to research through current public professional profiles before contacting: David Ha, Llion Jones, Jürgen Schmidhuber (invention/self-improvement); Charles Packer (memory); Georgi Gerganov (GGML); Alex Cheema (distributed inference); Sam Rodriques (scientific discovery); Richard Sutton (continual learning); Lianmin Zheng and Joseph Gonzalez (ML systems). Affiliations and willingness to collaborate must be rechecked; no assumed personal interest. No private contact hunting.

### Three tailored portfolios
A. Automated Invention: Sakana, Edison, DeepMind — AIE and one evaluated invention experiment.
B. Memory and Distributed Intelligence: Letta, EXO, Keen — FNA, HDI, one running demo and baseline.
C. Inference and Systems: GGML/HF, NVIDIA, Intel, Apple, xAI, Mistral, Cerebras — ai-for-slow-pc, source diff and repeatable benchmark.
For domestic research teams choose the closest of A/B/C. Send only 2–3 relevant links, 60–120 s video with English subtitles, one-page technical note, exact personal contribution, upstream/AI assistance, honest status. Prefer technical team/recruiter/public issue or PR when appropriate; do not spam.

### Hard constraints and lawful paths
Remote does not mean worldwide. Distinguish citizenship, actual residence, tax residence, work authorization, contract type, employer jurisdiction, sanctions and export control, bank/payment eligibility, access to proprietary software/technology, confidentiality, conflict-of-interest/IP duties. Obtain written HR/compliance approval before accessing restricted systems or agreeing to paid work. No false residence, payment intermediaries intended to bypass restrictions, VPN-based concealment or nominal relocation. Genuine relocation only if desired and legal; it does not automatically remove every restriction. Check local tax and employment rules with qualified specialists. Open-source public contributions are a possible separate route, not a guarantee of paid employment or exemption from applicable restrictions.
Official sources checked 17 Dec 2026: OFAC FAQ 1195 https://ofac.treasury.gov/faqs/1195 (certain covered services to Russia-based employees/contractors restricted); BIS EAR 746 https://www.bis.gov/regulations/ear/746 (technology/software controls); EU Commission sanctions FAQs https://finance.ec.europa.eu/eu-and-world/sanctions-restrictive-measures/sanctions-adopted-following-russias-military-aggression-against-ukraine_en . Not a legal determination.
Current location evidence: Letta https://www.letta.com/join-us/ explicitly fully in-person San Francisco; Sakana https://sakana.ai/careers/applied-research-engineer/ Tokyo hybrid for this role; HF https://apply.workable.com/huggingface/ lists regional remote roles, Russia eligibility unconfirmed; EXO https://team.exolabs.net/ roles page, location eligibility unconfirmed. Domestic remote search https://yandex.ru/jobs/vacancies?work_modes=remote does not prove a specific suitable role. All other eligibility unknown. Do not equate unknown with approved.

### English strategy (general)
Parallel tracks: use AI to draft/translate written technical communication, subtitles and rehearse interviews; learn high-frequency phrases for explaining problem, architecture, trade-offs, results and limitations. Live practice: 15–25 min daily, describe one own project in simple English, answer three follow-ups without translator, correct and repeat. Test by recording 90 seconds of explanation and answering a five-minute mock interview. Prefer written/asynchronous teams, ask if translation aids permitted; never misrepresent language level or use undisclosed assistance in assessments. Russian-speaking colleagues may help onboarding but are not a substitute for team language requirements.

### RCR — Recursive Candidate Reduction
Goal: select one first outreach target by mutual value, not prestige. Keep employment and research collaboration as separate tracks.
Gate: legal/contract/payment/technology access, geography and remote policy, required language and mandatory qualifications. Confirmed no -> park; unknown -> request clarification; confirmed yes -> eligible. Do not force exactly half if gates remove more. Score each remaining company on 0–5 with evidence and date: problem relevance 30%, demonstrable current skills 25%, work/remote feasibility 20%, communication feasibility 10%, ability to show useful result quickly 15%. Unknown is not a zero or confirmed score; mark unknown and resolve before final selection. Sensitivity test with weights +/-10 percentage points, normalize. Rank and retain top half, recheck using increasingly specific evidence: 16→8→4→2→1 where possible. If no eligible company, expand search. Keep runner-ups, reopen on new evidence. No hiring probability claims.
Provisional thematic shortlist 8: GGML/HF, EXO, Sakana, Letta, Edison, NVIDIA, Yandex Research, SberAI. For remote-from-Russia employment only, park Letta and the checked Sakana role; shortlist GGML/HF, EXO, Yandex, SberAI for eligibility inquiry, not confirmed eligibility. Initial practical pair: SberAI/internal mobility (if employed there) and Yandex Research; initial international open-source target: GGML/llama.cpp. If strict remote and no relocation, first investigate domestic internal R&D while building an upstream contribution. Final winner requires confirmation of actual team needs and hiring constraints.

### Next actions
1. Freeze a one-page English portfolio and one measurable contribution: reproduce inference benchmark; publish source diff, logs, correctness and limitations. Do not delay all outreach until AGI is implemented.
2. Ask recruiters/teams in shortlist whether they accept candidates working physically in Russia, permitted contract/payment and tool access, async communication, language and exact technical requirements. Use actual facts in private communication only.
3. Read one real issue/research question per candidate, map current skills to a concrete useful contribution; submit relevant public PR only under project rules.
4. Fill scorecard, narrow 8→4→2→1 with evidence; run a small targeted pilot for winner.
5. Apply or propose collaboration with a tailored package; track dates, replies, next action, stop after one appropriate follow-up.

English eligibility inquiry (private, adapt actual location): 
Hello, I am a Linux systems engineer and independent AI researcher working on efficient LLM inference and distributed AI systems. Before applying, could you confirm whether your team can consider a candidate working remotely from Russia, subject to your employment, export-control and compliance requirements? Is asynchronous written communication possible for this role? My public work: https://github.com/denis-linux/ai-for-slow-pc . Thank you.

Status: roadmap and provisional shortlist, no verified job offer or authorization. 

## Evidence-based Keen alignment (17.12.2026)
[Updated research track](KEEN-RESEARCH-ALIGNMENT.md) takes precedence over the earlier thematic outreach hypothesis. First reproduce the existing Physical Atari fork baseline; investigate real-time delays, continual learning and transfer, rather than pitching untested LLM orchestration as AGI. Public sources only; no affiliation or demonstrated result. [Research map](https://github.com/denis-linux/denis-linux/blob/main/RESEARCH-MAP.md).

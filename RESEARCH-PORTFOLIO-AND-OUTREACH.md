# Research portfolio and outreach — John Carmack & Elon Musk
Автор: Денис Коновалов. 17.12.2026. План профессионального позиционирования и технического знакомства. Письма не отправлены.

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
Письмо можно отправить уже сейчас как запрос технической обратной связи, честно указав статус проекта. Для заявки с сильным доказательством профессионализма нужны воспроизводимые измерения, собственный вклад и хотя бы один рабочий архитектурный прототип. Наличие вакансий, каналов связи и заинтересованности адресатов здесь не проверено. Контакт не осуществлялся.

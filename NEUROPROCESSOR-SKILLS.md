# NPS — Neuroprocessor Skill Architecture / Навыки нейропроцессора
16.12.2026 · Проект, не реализовано.
## Принцип
Навык — воспроизводимая способность, представленная алгоритмом, инструкцией или исполняемым инструментом с условиями применимости и проверкой. Алгоритм описывает как выполнить работу, инструмент исполняет операцию, опыт объясняет где и почему она сработала. Не каждый навык — детерминированный алгоритм: понимание, исследование и критика могут требовать LLM и эвристик. Не загружать отдельную модель на каждый навык.
## Готовые решения
[Agent Skills](https://agentskills.io/specification), [официальный репозиторий](https://github.com/agentskills/agentskills): SKILL.md с metadata name/description, instructions, optional scripts/references/assets; progressive disclosure — сначала описание, затем инструкция, затем ресурсы по необходимости. [Voyager](https://arxiv.org/abs/2305.16291), [код](https://github.com/MineDojo/Voyager): библиотека исполняемых навыков и улучшение по обратной связи в Minecraft; перенос на рабочие задачи требует тестов. [MCP SDK](https://github.com/modelcontextprotocol/python-sdk): вызов инструментов. [CoALA](https://arxiv.org/abs/2309.02427): память и действия языковых агентов.
## Архитектура
```mermaid
flowchart TD
 G["🎯 Задача"] --> R["🗂️ Каталог навыков"]
 R --> S{"Есть подходящий?"}
 S -->|Да| L["📄 SKILL.md"]
 L --> T["⚙️ Скрипт / MCP / LLM"]
 T --> V["🛡️ Тест результата"]
 V -->|Успех| O["✅ Результат"]
 V -->|Ошибка| F["🔍 Диагностика"]
 S -->|Нет| F
 F --> E["🗄️ Поиск готового опыта и решений"]
 E --> C["🧪 Кандидат навыка"]
 C --> Q["Независимые тесты и разрешение"]
 Q -->|Пройдено| R
 Q -->|Не пройдено| P["Отчёт / исправление в бюджете"]
```
## Структура (предлагаемая, не созданный runtime)
skills/<skill-name>/SKILL.md, scripts/, references/, assets/. Отдельный внутренний registry хранит version, status(candidate/verified/deprecated), required_permissions, inputs_schema, outputs_schema, test_refs, source_refs, metrics, backend(deterministic/MCP/LLM), owner, rollback_version. Не смешивать внутренние поля с обязательным стандартом Agent Skills. Git хранит версии инструкций и кода, OpenViking индексирует опыт/описания, MCP предоставляет инструменты. Не индексировать секреты. Навыки загружать по требованию в [CCS](CYCLIC-CONTEXT-SWITCHING.md) с [общим бюджетом](CONTEXT-BUDGET-AND-COMPRESSION.md).
## Приоритет выполнения
1. Определи цель и критерий успеха.
2. Найди готовый проверенный навык через каталог; проверяй условия/версию/права.
3. Если достаточно обычной функции или скрипта, выполняй её без лишнего LLM-вызова (только разрешённые действия). Иначе загрузи инструкцию и минимальный опыт, используй одну LLM и инструменты.
4. Проверь результат независимым тестом; при ошибке локализуй причину, а не повторяй тот же prompt.
5. Если навыка нет, найди существующий инструмент/методологию, адаптируй. Только при отсутствии готового создай кандидата. Изолированное тестирование, проверка побочных действий, разрешение на рискованные операции. Непроверенный кандидат не активируется автоматически.
6. Сохрани подтверждённый навык, тесты, источник, версию; при повторной задаче используй. Обновляй статистику успешности, регрессии и стоимость. Возможен rollback.
## Первые навыки
memory-search (найти и прочитать источник), evidence-verify (проверить ссылку/цитату и смысл), context-budget (посчитать и ограничить токены), procedure-reconstruct (восстановить шаги и условия), contact-lookup (найти подтверждённого ответственного), skill-select (выбрать достаточный навык), skill-learn (извлечь кандидат из подтверждённого опыта). Это первые функции существующего [реестра 25 процессоров](NEUROPROCESSOR-ARCHITECTURE.md), не новые физические модели. Сначала memory-search, evidence-verify и context-budget. Сравнить прямой LLM, LLM+память, LLM+память+навыки на повторяемых и новых задачах. Метрики: успех, повторное использование, токены, время, отрицательный перенос, побочные действия. 
## Пример
Вопрос «проверить память Linux»: готовый read-only навык вызывает free -h и проверяет exit code; не нужно каждый раз генерировать скрипт. Новый вопрос о неизвестном сбое: поиск опыта → инструкция → безопасный тест → кандидат навыка → проверка → регистрация. Наличие текста в переписке не означает успешный тест. 

## Professional Unit Architecture (PUA)

[Профессиональный юнит: LLM1 и оператор памяти](PROFESSIONAL-UNIT-ARCHITECTURE.md) — композиция профессий из существующих нейропроцессоров, детерминированная передача оригиналов, опциональная LLM2, подбор моделей по тестам, CCS и A2A. Приоритет: прямой OpenViking search/read, затем специализированная LLM2 только при измеренной необходимости. Проект.


## FNA — постоянная функция, сменяемая рабочая память (16.12.2026)
[Каноническая спецификация FNA/1](FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md). Нейропроцессор сохраняет основную функцию и базовые навыки; меняется доступный опыт, не веса и не вся долговременная память. LLM2 — специализированный управляющий контекстом: определяет потребность, выбирает источники и формирует KEEP/EVICT/LOAD. Контроллер проверяет права, оригиналы, закреплённые факты и бюджет, затем собирает новый контекст. EVICT исключает из prompt, не удаляет архив. При нехватке знаний запрашивается память; при нехватке способности — другой специалист в пределах разрешений. Простой поиск и проверенный скрипт сохраняют программный fast path; интеллектуальная роль управления памятью не сводится к поисковику.  Проектное уточнение, не заявление о реализованном runtime.


## Experience-based professional specialization — 17.12.2026
Each Python/C/Linux/research Unit can use the same fitting base weights with a distinct private domain experience and tools. Task → local retrieval → execution → independent test → record failure/correction or verified success → extract reusable skill → held-out regression → accept or reject. Logs alone do not establish learning; compare fixed baseline, retrieval, tested skills and optional fine-tuning separately. Store provenance, version, domain, applicability, failures and tests; never automatically promote unverified self-corrections. Compare transfer, quality, time and memory at equal task constraints. Preserve AU/1 private memory, local-first and permission hierarchy; do not require a separate weight copy per role. Hypothesis, not implemented.

# Журнал проверки автоматизации и CI

Дата локальной проверки: 2026-12-23. Python 3.12.5, pytest 9.0.2; Windows, изолированное .venv, приложение использует стандартную библиотеку. Данные в памяти. Полный список установленных зависимостей [pip-freeze.txt](results/pip-freeze.txt), [pip-check.txt](results/pip-check.txt).

База ПЗ7: `ebf59354a0eac9dd39f3afe78daba6c3399b8649` (локальная интегрированная версия, так как результаты ПЗ7 ещё не опубликованы). Проверенная версия файлов тестов и workflow: `ceedd35c8ef9aca4e67aee128036579549694270`. В удалённый репозиторий ничего не отправлено. Реальные ссылки на Actions, PR и точные удалённые хеши появятся после публикации командой.

| Событие / набор | Версия | Статус / локальный журнал |
|---|---|---|
| Сбор | ceedd35c8ef9 | 37 collected, код 0 ([collect](results/collect.txt)) |
| Полный набор | ceedd35c8ef9 | 37 passed, код 0 ([full](results/full.txt)) |
| Push feature/** (эквивалент команды локально) | ceedd35c8ef9 | 34 passed, 3 deselected, код 0 ([feature](results/feature.txt)); удалённый запуск Not Run |
| Push main smoke (эквивалент команды локально) | ceedd35c8ef9 | 3 passed, 34 deselected, код 0 ([smoke](results/smoke.txt)); удалённый запуск Not Run |
| Интеграционный набор | ceedd35c8ef9 | 1 passed, 36 deselected, код 0 ([integration](results/integration.txt)) |
| PR full, демонстрационный отказ локально | 78dac4757798 | 1 failed, 36 passed, код 1 ([demo-failed-full](results/demo-failed-full.txt)); Actions Not Run |
| Feature demo, отказ локально | 78dac4757798 | 1 failed, 33 passed, 3 deselected, код 1 ([demo-failed-feature](results/demo-failed-feature.txt)) |
| Smoke demo, локально | 78dac4757798 | 3 passed, 34 deselected ([demo-smoke-unaffected](results/demo-smoke-unaffected.txt)) |
| PR full, восстановление локально | cc39b553f1ed | 37 passed, код 0 ([demo-restored-full](results/demo-restored-full.txt)); Actions Not Run |
| Feature demo, восстановление локально | cc39b553f1ed | 34 passed, 3 deselected ([demo-restored-feature](results/demo-restored-feature.txt)) |
| Проверка регрессии на исходном модуле ПЗ6 | 7267419f1f21 | 2 failed, 8 deselected, код 1 ([bug-regression-baseline](results/bug-regression-baseline.txt)); обе проверки выявили старые дефекты |

## Демонстрационная ветка

Ветка `feature/ci-failure-demo` создана от локальной корректной версии `ceedd35c8ef9aca4e67aee128036579549694270`. Коммит `78dac47577987cbda827a395cf68e162c9e122ec` временно меняет ожидание test_sell_success с 1030 на 1031 при неизменной программе. Pytest показал `assert 1030 == 1031`, код 1 (ошибка тестового ожидания). Коммит `cc39b553f1ed964ec7a14dd3d564247876b0bf6d` возвращает ожидаемые 1030, полный набор и feature-набор проходят. Smoke не включал этот тест и при демонстрации остался зелёным. Дефектная версия в интегрированную ветку не сливалась. Восстановленный тестовый код совпадает с исходным проверенным кодом.

## Политика защиты main

Предлагаемая настройка: Pull Request обязателен, required status check выбирается после фактического появления проверки job quality из workflow PR quality, обязательный review другого участника при наличии прав, без обхода. Статус smoke после merge не подходит как блокирующий check. Пока публикация запрещена пользователем, настройка GitHub и проверка технического запрета Not Run. Правило команды: при Failed, Pending или отсутствии обязательного check PR не сливается.

## Что зафиксировать после разрешённой публикации

1. Вкладка Actions: прогон Feature tests при push `feature/ci-setup`, прогон PR quality при открытом PR и Smoke main после merge. Сохранить реальные URL и снимки job, хеш, событие, статус.
2. В Settings -> Rules -> Rulesets или Branches после первой успешной проверки включить PR и фактически показанный check quality; подтвердить обязательное независимое ревью. Если нет прав/доступности, записать причину и командное правило, не менять видимость проекта.
3. Создать `feature/ci-failure-demo` от свежего main. Скопировать только указанное временное ожидание 1031, сделать коммит и push, открыть PR без слияния. Дождаться красного Feature и PR quality. Сохранить ссылку или снимок отказа, проверить недоступность merge без обхода. Затем исправить ожидание на 1030 отдельным коммитом, push, дождаться успешных запусков. Закрыть демонстрационный PR без merge, сохранив обе ссылки. Локальные демонстрационные хеши заменить фактическими удалёнными в итоговом отчёте.
4. Обновить main, снова выполнить все тесты, записать реальную версию, заполнить журнал и отчёты. Не выдавать локальные логи за Actions.


## Фактическая публикация ПЗ8

- PR https://github.com/BlackVlex/program_engineering/pull/23, merge de51c88d4914ef9319a46926d1b0064b855405e3
- PR https://github.com/BlackVlex/program_engineering/pull/24, merge 2646ab7b5de1c73351abc136dcf8048cd20d9cba
- PR https://github.com/BlackVlex/program_engineering/pull/25, merge a8d2531a75b736a3e833a3d49fc0be235fa67f7c
- PR https://github.com/BlackVlex/program_engineering/pull/26, merge 1a2da909be0c8288917a9917438bb1cde2d7d712
- Демонстрация https://github.com/BlackVlex/program_engineering/pull/27 (закрыт без merge).
- База main: 1a2da909be0c8288917a9917438bb1cde2d7d712.
- Защита main: Защита main включена (PR, 1 approve, check quality); при красном PR слияние было заблокировано.

full: ============================= 37 passed in 0.13s ==============================
smoke: 3 passed, 34 deselected in 0.02s
feature: 34 passed, 3 deselected in 0.06s
integration: ====================== 1 passed, 36 deselected in 0.04s =======================
collect: 37 tests collected in 0.01s

Красный и зелёный прогоны:
{
  "pr": "https://github.com/BlackVlex/program_engineering/pull/27",
  "failed": {
    "quality": {
      "status": "failure",
      "url": "https://github.com/BlackVlex/program_engineering/actions/runs/51443081938/job/158965215937",
      "sha": "fc2417c05d9d43b4c3dfbee53ea514a6c52f9765"
    },
    "feature-tests": {
      "status": "failure",
      "url": "https://github.com/BlackVlex/program_engineering/actions/runs/51442877873/job/158964518500",
      "sha": "fc2417c05d9d43b4c3dfbee53ea514a6c52f9765"
    }
  },
  "restored": {
    "quality": {
      "status": "success",
      "url": "https://github.com/BlackVlex/program_engineering/actions/runs/51443416359/job/158966374229",
      "sha": "17934de76c9984470e13815c09b059bcf0ffcdff"
    },
    "feature-tests": {
      "status": "success",
      "url": "https://github.com/BlackVlex/program_engineering/actions/runs/51443405890/job/158966336963",
      "sha": "17934de76c9984470e13815c09b059bcf0ffcdff"
    }
  }
}

GitHub Actions:
- PR quality, pull_request, feature/ci-failure-demo, success: https://github.com/BlackVlex/program_engineering/actions/runs/51443416359
- Feature tests, push, feature/ci-failure-demo, success: https://github.com/BlackVlex/program_engineering/actions/runs/51443405890
- PR quality, pull_request, feature/ci-failure-demo, failure: https://github.com/BlackVlex/program_engineering/actions/runs/51443081938
- Feature tests, push, feature/ci-failure-demo, failure: https://github.com/BlackVlex/program_engineering/actions/runs/51442877873
- Smoke main, push, main, success: https://github.com/BlackVlex/program_engineering/actions/runs/51439681832
- PR quality, pull_request, feature/ci-setup, success: https://github.com/BlackVlex/program_engineering/actions/runs/51439524315
- Feature tests, push, feature/ci-setup, success: https://github.com/BlackVlex/program_engineering/actions/runs/51439315501

Фактические независимые ревью:
- PR #23: Независимое одобрение не найдено
- PR #24: Независимое одобрение не найдено
- PR #25: Независимое одобрение не найдено
- PR #26: Независимое одобрение не найдено

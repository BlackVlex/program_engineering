# Проверка автотестов

При локальной подготовке ИИ-помощник проверил все четыре файла: связи и ожидания по TC, отсутствие копирования производственного кода, изоляцию фикстур, использование относительных путей, наличие негативных и граничных проверок, точные ожидаемые значения, корректность smoke/integration-маркеров. Проверен полный сбор pytest и запуск отдельных файлов. На старой версии каравана два регрессионных теста дали Failed, на исправленной Passed.

| Автор по распределению | Файл | Назначенный проверяющий | Что проверить в PR |
|---|---|---|---|
| Суркин Илья | test_map.py, pytest.ini, requirements-dev.txt | Панкратов | Границы обеих осей, маркеры, фикстуры, проверка ввода |
| Панкратов Иван | test_trading.py | Игнатушин | Баланс, инвентарь, ошибки, точные граничные значения |
| Игнатушин Владимир | test_caravan.py, test_integration.py | Суркин | BUG-01/02, реальные модули, общий инвентарь и результаты |
| Игнатушин Владимир | .github/workflows/*.yml | Суркин | Три события, версии, команды, permissions contents: read |

Личное ревью участников, ссылки на PR и одобрения на GitHub добавляются после реальной публикации. Локальная техническая проверка выполнена ИИ-помощником; личное согласование ещё не зафиксировано.

Индивидуальные тесты и отчёты Панкратова и Игнатушина публикуются одним PR каждого. Игнатушин дополнительно объединяет интеграционный тест со своими тестами. Сценарий отказа и восстановления CI выполняет Панкратов, результат проверяет Игнатушин. Финальный PR Суркина проверяет Панкратов. Старые дефекты вручную воспроизводить повторно не требуется: сохранено фактическое доказательство в bug-regression-baseline.txt, а на актуальной версии запускаются регрессионные автотесты.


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

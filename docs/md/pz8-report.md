# ПЗ №8. Автоматизированное тестирование и CI

Дата локальной проверки 2026-12-23. Базовая версия ПЗ7: `ebf59354a0eac9dd39f3afe78daba6c3399b8649`. Проверенная версия автоматизированных тестов и workflow: `ceedd35c8ef9aca4e67aee128036579549694270`. База и изменения ПЗ7 находятся локально; публикация ожидает команды пользователя. Для проверки использованы Python 3.12.5, pytest 9.0.2, Windows, .venv и данные в памяти.

## 1. Получение версии и распределение

| Участник | Модуль и сценарии | Проверок | Локальный коммит |
|---|---|---:|---|
| Суркин Илья | Карта, ФТ-08 / UC-03, TC-MAP-01..16 | 16 | f0fed8fdfb63dfcd4e652e86221bd6027253938d |
| Панкратов Иван | Торговля, ФТ-04 / UC-02, TC-TR-01..10 | 10 | 01535e5ad2773c7154552a7f6c3e1cce4a9c0a87 |
| Игнатушин Владимир | Караваны, ФТ-05 / UC-04, TC-RAID-01..09,11 | 10 | c80babbcf9985f7ee2c3e443db5d517272185644 |
| Команда (координатор Игнатушин) | TC-E2E-01 | 1 | 927903c69304b30280bd4ade28b9fc0b5ed34027 |

## 2. Подготовка среды и структура

В корне проекта добавлены pytest.ini, requirements-dev.txt, дополнен .gitignore. Тесты: tests/automated/test_map.py, test_trading.py, test_caravan.py, test_integration.py. Установка `python -m venv .venv`, `.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`. Зависимости приложения входят в стандартную библиотеку. Локальные окружения и кэши исключены из Git.

## 3-4. Учебные упражнения unittest и pytest

В отдельном учебном каталоге вне командного проекта выполнены функция reserve и две проверки unittest (2 OK), затем восемь проверок pytest (8 Passed) с параметризацией и фикстурой. Учебные тесты не обнаруживаются при запуске pytest командного продукта. [Лог unittest](../../tests/automated/results/tutorial-unittest.txt), [лог pytest](../../tests/automated/results/tutorial-pytest.txt).

## 5. Индивидуальные автотесты и связь с ПЗ7

[Матрица ФТ, UC и TC](../../tests/automated/coverage.md). Использованы фикстуры run_path, свежие Market/Raid, параметризация граничных координат и количества ресурсов, monkeypatch входа CLI, capsys для наблюдаемого результата. Arrange: подготовка контролируемого состояния. Act: реальный вызов. Assert: сравнение с заранее известным ожиданием. Блокировки обмена, отправки разведки, маршрута и выбора действия в засаде сохраняются. Регрессионные проверки TC-RAID-08 и TC-RAID-09 оба падают на исходном коде и проходят на исправленной версии ПЗ7.

## 6. Командный интеграционный тест

TC-E2E-01 автоматизирован через реальный app.main(). После перехвата каравана 7 с грузом 3 железа проверяются 47 бойцов и снабжение 94. Рынок видит 3 железа; продажа 2 приводит к остатку 1, балансу 1050. Отряд видит общий остаток 1. Запрос разведки (72,34) показывает 150 пехотинцев и лагерь. Это взаимодействие трёх модулей через общий компонент, а не независимые вызовы.

## 7. Локальные запуски

| Команда | Результат |
|---|---|
| python -m pytest --collect-only -q | 37 collected |
| python -m pytest -q | 37 Passed |
| python -m pytest -m smoke -q | 3 Passed, 34 deselected |
| python -m pytest -m "not smoke" -q | 34 Passed, 3 deselected |
| python -m pytest -m integration -v | 1 Passed, 36 deselected |

## 8. Тематические ветки и взаимная проверка

Локальные ветки feature/pz8-map-tests, feature/pz8-trading-tests, feature/pz8-raid-tests, feature/pz8-integration и feature/ci-setup содержат отдельные логические коммиты. [План независимого ревью](../../tests/automated/review.md). Фактическая локальная проверка ИИ-помощником проведена. Человеческое ревью и PR ещё не опубликованы. План публикации на GitHub оптимизирован: Суркин (среда и карта, проверяет Панкратов), Панкратов (торговля и индивидуальный отчёт, проверяет Игнатушин), Игнатушин (караваны, интеграционный тест и индивидуальный отчёт, проверяет Суркин), Игнатушин (CI, проверяет Суркин), Панкратов (демонстрация CI без merge, результаты проверяет Игнатушин), затем общий и индивидуальный отчёты Суркина (проверяет Панкратов). Локальные коммиты разделены исторически; на GitHub интеграционный тест входит в PR Игнатушина.

## 9-12. Политика и конфигурация CI

| Событие | Workflow / job | Команда |
|---|---|---|
| push feature/** | features.yml / feature-tests | python -m pytest -m "not smoke" -q |
| pull_request в main | pr.yml / quality | python -m pytest -q |
| push main | smoke.yml / smoke | python -m pytest -m smoke -q |

Каждый workflow использует ubuntu-latest, checkout@v6, setup-python@v5 с Python 3.12, установку requirements-dev.txt, permissions contents: read. Smoke запускается после изменения main; quality используется для допуска PR. CI проверяет изменения; доставка и развёртывание относятся к ПЗ9.

## 13-14. Публикация workflow и контроль слияния

Настройки готовы. GitHub Actions, обязательный check quality и блокировка красного PR пока Not Run, поскольку пользователь запретил публикацию. Владелец после первого успешного прогона выбирает реально появившийся quality check в Settings -> Rules/Branches, требует PR и Review при наличии прав. До технической защиты действует правило команды: при красном/ожидающем/отсутствующем check merge запрещён. При недоступной настройке фиксируется причина. Снимки и URL GitHub добавляются после выполнения, локальные логи не считаются удалённым CI.

## 15. Демонстрация отказа и восстановления

В локальной ветке feature/ci-failure-demo коммит `78dac47577987cbda827a395cf68e162c9e122ec` временно изменил test_sell_success: ожидаемое 1031 вместо 1030. Полный набор: 1 Failed, 36 Passed, код 1; feature: 1 Failed, 33 Passed; smoke: 3 Passed. Коммит `cc39b553f1ed964ec7a14dd3d564247876b0bf6d` возвращает 1030. После него 37 Passed и 34 Passed в feature-наборе. Ошибка демонстрационная, производственный код не изменён. Дефектная ветка не интегрирована. После разрешения публикации отдельно показать красный PR и зелёный повтор, закрыть PR без merge.

## 16. Итог и ограничения

[Журнал автоматизации/CI](../../tests/automated/ci-log.md), [фактические логи](../../tests/automated/results/). README, CONTRIBUTING, instructions запуска, общий и индивидуальные отчёты обновлены. Локальная реализация готова; остаются фактические действия на GitHub (проверки feature, PR, smoke, демонстрационный PR, настройка защиты), реальное взаимное ревью, ссылки на опубликованные коммиты и окончательная проверка Word участниками. Ничего на GitHub не отправлено.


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

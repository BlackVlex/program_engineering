# Индивидуальный отчёт: Суркин Илья

**Учётная запись:** @BlackVlex
**Роль:** Тестировщик, ответственный за репозиторий

## 1. Выполненная часть работы
1. Организация структуры Git-репозитория в соответствии с требованиями ПЗ №4.
2. Настройка файлов `.gitignore` и `CONTRIBUTING.md`.
3. Перенос и форматирование вариантов использования в Markdown:
   - UC-02 (UC-03 по таблице ПЗ3) «Торговля ресурсами»
   - UC-05 (UC-04 по таблице ПЗ3) «Строительство зданий в провинции»
4. Подготовка индивидуальных отчётов в форматах `.md` и `.docx`.

## 2. Связь с функциональными требованиями
- **ФТ-04:** Торговля ресурсами (покупка, продажа, обмен, влияние на армию).
- **ФТ-06:** Строительство зданий в провинциях (возведение за игровую валюту, влияние на экономику и оборону).

## 3. Размещённые файлы
| Файл | Назначение |
|------|------------|
| `docs/md/surkin-report.md` | Рабочая Markdown-версия индивидуального отчёта |
| `docs/doc/surkin-report.docx` | Итоговая Word-версия для сдачи |
| `CONTRIBUTING.md` | Правила командной работы |
| `.gitignore` | Список игнорируемых файлов |

## 4. Проверка и вклад в команду
- Проведена проверка структуры репозитория на соответствие шаблону ПЗ №4.
- Настроены относительные ссылки в `README.md`.
- Осуществлён ревью изменений других участников перед слиянием в ветку `main`.
- Word-версии сверены с Markdown перед фиксацией коммита.

# ПЗ №7. Перекрёстное тестирование

Участник: Суркин Илья. Назначенный объект: Карта и разведка, разработчик Игнатушин Владимир; ФТ-08 / UC-03 / SD-03.

Базовая версия `7267419f1f2116b6f82cbfc27521ab9cc6e01dda`; дата 2026-12-23. Подготовлено 18 тест-кейсов с конкретными данными и ожиданиями. Исходный результат: Passed 16, Failed 0, Blocked 2, Not Run 0. После исправлений повторно проверено 16 доступных случаев: Passed 16, Failed 0. Версия `9a889007e979b7690499b758e6c149be86e50c62`.

Тест-кейсы: tests/manual/test-cases/surkin.md. Исходный журнал: tests/manual/test-results/surkin-run-01.md. Повторный журнал: tests/manual/test-results/surkin-run-02.md. Данные и покрытие: tests/manual/test-data/README.md, tests/manual/coverage.md.

Проверены границы координат, осмотр, разведка, отсутствие данных, неверный ввод. Отправка разведчиков и маршруты заблокированы. Подготовлен командный TC-E2E-01 и сводка.

Фактические прогоны выполнены локальным ИИ-помощником. Личная ручная проверка, согласование и ревью PR назначенным участником ещё ожидаются.

# ПЗ №8. Автоматизированное тестирование и CI

Участник: Суркин Илья. Объект проверки: Карта и разведка Игнатушина. Связь: ФТ-08, UC-03, SD-03, TC-MAP-01..16.

Исходная локальная база ПЗ7 `ebf59354a0eac9dd39f3afe78daba6c3399b8649`. Среда: Python 3.12.5, pytest 9.0.2, Windows, новые фикстуры для каждого теста. Проверенная версия `ceedd35c8ef9aca4e67aee128036579549694270`. Собственный файл `tests/automated/test_map.py`; локальный коммит `f0fed8fdfb63dfcd4e652e86221bd6027253938d`.

Граничные координаты на X и Y, выход за границы, разведка, отсутствие данных, неверные координаты и неизвестное действие. Реализованы настройки pytest и dev-зависимости. Три workflow публикует Игнатушин. Подготовлены правила защиты main, журнал отказа и восстановления, навигация и общий отчёт.

Результат своего файла на 2026-12-23: 16 Passed, 0 Failed. Полный набор команды: 37 Passed. Журнал: tests/automated/results/surkin.txt. Матрица исходных TC: tests/automated/coverage.md. Нереализованные альтернативы из ПЗ7 остаются Blocked, в автотесты не добавлены заглушки.

Назначенный независимый проверяющий: Панкратов Иван. Ссылки на реальные проверки и коммиты приведены ниже. Реальная локальная проверка выполнена ИИ-помощником, личное PR Review ожидает участников. На момент локальной подготовки GitHub Actions и защита ветки ещё не выполнялись.

Коммит CI `ceedd35c8ef9aca4e67aee128036579549694270`. Smoke 3 Passed, feature 34 Passed, integration 1 Passed. Демонстрационные коммиты: отказ `78dac47577987cbda827a395cf68e162c9e122ec`, восстановление `cc39b553f1ed964ec7a14dd3d564247876b0bf6d`. Ссылки на удалённые прогоны заполняются после разрешения публикации.

План публикации: собственные тесты и среда, проверка двух PR Игнатушина, после демонстрации Панкратова без merge командный и индивидуальный отчёты. Индивидуальные отчёты коллег входят в их собственные PR.

## Фактический результат публикации

Коммит автотестов: https://github.com/BlackVlex/program_engineering/commit/e4cd2314c2f29042635622195398c5c8cd76b6c4. Локальная проверка: full: ============================= 37 passed in 0.13s ==============================.

Проверенный чужой PR: https://github.com/BlackVlex/program_engineering/pull/25.

Одобрение от моего аккаунта на GitHub: не обнаружено; факт личного ревью требует подтверждения.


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

# ПЗ №9. Контейнеризация и доставка

Участник: Суркин Илья (BlackVlex).

Доставка по digest или проверенному CI TAR, инструкции и итоговый отчёт. Локальный TAR загружен и smoke PASS на той же машине. Независимый pull и запуск ожидают публикации. Проверяет feature/docker-delivery и feature/pz9-failure-demo, настраивает обязательный verify-image.

Локальные результаты получены при подготовке задания. Личное ревью, удалённые ссылки, CI и фактические результаты публикации будут добавлены после выполнения этапов.

GHCR digest: ghcr.io/blackvlex/program_engineering@sha256:d51022c911f144e3f28f40ff7005c2d5cf17771661d3201933c3f21bd01f13d7
CI: https://github.com/BlackVlex/program_engineering/actions/runs/51453733533
Ревизия 141a1b2bc1a2413b812fc4ef818f05a157f1e9ab. Smoke PASS.

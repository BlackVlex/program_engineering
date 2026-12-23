# Индивидуальный отчёт: Панкратов Иван
**Учётная запись:** @ivanp
**Роль:** Лидер команды, интервьюер

## 1. Выполненная часть работы
* Проведение интервью с заказчиком/спонсором для выявления первичных требований к проекту (составление списка из 23 вопросов и фиксация ответов).
* Формирование и описание функциональных и нефункциональных требований на основе результатов интервью.
* Распределение задач и вариантов использования между участниками команды.
* Перенос и форматирование вариантов использования в Markdown:
  * UC-01 «Ведение сражения с римской армией»
  * UC-02 (UC-04 по таблице ПЗ3) «Грабёж вражеского каравана»
* Подготовка индивидуальных отчётов в форматах `.md` и `.docx`.

## 2. Связь с функциональными требованиями
* **ФТ-02:** Ведение сражений с римской армией на территории Японии (прямой бой и управление отрядами, фланговые атаки, мораль противника, захват командиров, использование окружения).
* **ФТ-05:** Грабёж вражеских караванов (перехват караванов, бой с охраной, получение ресурсов и ослабление снабжения противника).

## 3. Размещённые файлы
| Файл | Назначение |
| --- | --- |
| `docs/md/pankratov-report.md` | Рабочая Markdown-версия индивидуального отчёта |
| `docs/doc/pankratov-report.docx` | Итоговая Word-версия для сдачи |
| `report.docx` | Общий отчёт по интервью, требованиям и вариантам использования |

## 4. Проверка и вклад в команду
* Проведено интервью и зафиксирована концепция проекта (сеттинг, ЦА, функционал, технологические ограничения).
* Осуществлено общее руководство проектом, координация участников и контроль сроков.
* Построена диаграмма последовательности (SD-01) для ключевого боевого механики (Ведение сражения, основной поток и альтернативный поток A1 «Поражение»).
* Согласованы варианты использования и структура отчёта с преподавателем (Храмов Д.Э.).
* Word-версии сверены с Markdown перед фиксацией коммита.


# ПЗ №7. Перекрёстное тестирование

Участник: Панкратов Иван. Назначенный объект: Торговля ресурсами, разработчик Суркин Илья; ФТ-04 / UC-02 / SD-02.

Базовая версия `7267419f1f2116b6f82cbfc27521ab9cc6e01dda`; дата 2026-12-23. Подготовлено 11 тест-кейсов с конкретными данными и ожиданиями. Исходный результат: Passed 10, Failed 0, Blocked 1, Not Run 0. После исправлений повторно проверено 10 доступных случаев: Passed 10, Failed 0. Версия `9a889007e979b7690499b758e6c149be86e50c62`.

Тест-кейсы: tests/manual/test-cases/pankratov.md. Исходный журнал: tests/manual/test-results/pankratov-run-01.md. Повторный журнал: tests/manual/test-results/pankratov-run-02.md. Данные и покрытие: tests/manual/test-data/README.md, tests/manual/coverage.md.

Проверены покупка, продажа, нехватка денег, выход за границы количества, неизвестный ресурс. Обмен заблокирован. В собственной зоне ответственности подготовлены локальные исправления BUG-01 и BUG-02 в модуле каравана.

Фактические прогоны выполнены локальным ИИ-помощником. Личная ручная проверка, согласование и ревью PR назначенным участником ещё ожидаются.

# ПЗ №8. Автоматизированное тестирование и CI

Участник: Панкратов Иван. Объект проверки: Торговля ресурсами Суркина. Связь: ФТ-04, UC-02, SD-02, TC-TR-01..10.

Исходная локальная база ПЗ7 `ebf59354a0eac9dd39f3afe78daba6c3399b8649`. Среда: Python 3.12.5, pytest 9.0.2, Windows, новые фикстуры для каждого теста. Проверенная версия `ceedd35c8ef9aca4e67aee128036579549694270`. Собственный файл `tests/automated/test_trading.py`; локальный коммит `01535e5ad2773c7154552a7f6c3e1cce4a9c0a87`.

Покупка, продажа, недостаток денег и товара, 0 и границы количества 1/39/40/41, неизвестный ресурс. Market создаётся заново; консольный тест нуля проверяет публичный обработчик. Демонстрационная ошибка намеренно изменяла ожидаемый баланс продажи 1030 на 1031; после восстановления корректного ожидания тест снова проходит. 10 исполнений включают TC-TR-02/09 с одинаковым входом и различным акцентом.

Результат своего файла на 2026-12-23: 10 Passed, 0 Failed. Полный набор команды: 37 Passed. Журнал: tests/automated/results/pankratov.txt. Матрица исходных TC: tests/automated/coverage.md. Нереализованные альтернативы из ПЗ7 остаются Blocked, в автотесты не добавлены заглушки.

Назначенный независимый проверяющий: Игнатушин Владимир. Ссылки на реальные проверки и коммиты приведены ниже. Реальная локальная проверка выполнена ИИ-помощником, личное PR Review ожидает участников. На момент локальной подготовки GitHub Actions и защита ветки ещё не выполнялись.

План публикации: один PR feature/pz8-trading-tests включает тесты, фактический журнал и индивидуальный отчёт. Панкратов проверяет PR карты и итоговый отчёт Суркина. После CI выполняет демонстрацию красного и зелёного прогона в ветке feature/ci-failure-demo.

## Фактический результат публикации

Коммит автотестов: https://github.com/BlackVlex/program_engineering/commit/576899b99de4ecc95b99ee476f0bd0cacafa2dbb. Локальная проверка: ============================= 26 passed in 0.16s ==============================.

Проверенный чужой PR: https://github.com/BlackVlex/program_engineering/pull/23.

Одобрение от моего аккаунта на GitHub: не обнаружено; факт личного ревью требует подтверждения.

# ПЗ №9. Контейнеризация и доставка

Участник: Панкратов Иван (26ivanP).

Runtime Dockerfile, .dockerignore, requirements.txt, smoke и диагностика; демонстрация отказа в отдельной ветке. Локально runtime PASS, диагностика PASS, контролируемый отказ 1 failed / 36 passed и восстановление 37 passed. Журналы runtime-*.txt и demo-*.txt. Проверяет PR feature/pz9-tests и docs/pz9-final.

Локальные результаты получены при подготовке задания. Личное ревью, удалённые ссылки, CI и фактические результаты публикации будут добавлены после выполнения этапов.

Опубликованный кандидат edda13a0d9ce13dd017081ea2e1b93eba0b18c23. Runtime smoke и диагностика успешны.

# ПЗ9. Подтверждения этапов

## Фактические ссылки на PR и проверки

runtime: https://github.com/BlackVlex/program_engineering/pull/29

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51452093503/job/158995841747

Review: Vovangg APPROVED https://github.com/BlackVlex/program_engineering/pull/29#pullrequestreview-6487808354

tests: https://github.com/BlackVlex/program_engineering/pull/30

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51452962680/job/158998770595

Review: 26ivanP APPROVED https://github.com/BlackVlex/program_engineering/pull/30#pullrequestreview-6487861041

cd: https://github.com/BlackVlex/program_engineering/pull/31

verify-image: success https://github.com/BlackVlex/program_engineering/actions/runs/51453511912/job/159000676803

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51453511796/job/159000676353

Review: BlackVlex APPROVED https://github.com/BlackVlex/program_engineering/pull/31#pullrequestreview-6487893977

demo: https://github.com/BlackVlex/program_engineering/pull/32

verify-image: success https://github.com/BlackVlex/program_engineering/actions/runs/51458619423/job/159017979850

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51458619421/job/159017979602

delivery: https://github.com/BlackVlex/program_engineering/pull/33

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51463326571/job/159033915766

verify-image: success https://github.com/BlackVlex/program_engineering/actions/runs/51463326512/job/159033915743

Review: Vovangg APPROVED https://github.com/BlackVlex/program_engineering/pull/33#pullrequestreview-6488453522

Demo commit: https://github.com/BlackVlex/program_engineering/commit/bb223a9e2231a8409a5064709c7e663b5a10c974

quality: failure https://github.com/BlackVlex/program_engineering/actions/runs/51458363156/job/159017087972

verify-image: failure https://github.com/BlackVlex/program_engineering/actions/runs/51458363128/job/159017086744

Demo commit: https://github.com/BlackVlex/program_engineering/commit/f55d6aec7c5d9cb59888a7fe3b9f462e99350103

verify-image: success https://github.com/BlackVlex/program_engineering/actions/runs/51458619423/job/159017979850

quality: success https://github.com/BlackVlex/program_engineering/actions/runs/51458619421/job/159017979602

Push main Smoke main: success https://github.com/BlackVlex/program_engineering/actions/runs/51452318995

Push main Smoke main: success https://github.com/BlackVlex/program_engineering/actions/runs/51453135822

Push main Docker delivery: success https://github.com/BlackVlex/program_engineering/actions/runs/51453733533

Push main Smoke main: success https://github.com/BlackVlex/program_engineering/actions/runs/51453733619

Push main Smoke main: success https://github.com/BlackVlex/program_engineering/actions/runs/51463428400

Push main Docker delivery: success https://github.com/BlackVlex/program_engineering/actions/runs/51463427577

Защита: Active ruleset protect-main на main: обязательный PR, 1 approve, обязательные checks quality и verify-image, пустой bypass list; красный PR #32 закрыт без merge

# delivery

Участник: Суркин Илья.

GHCR digest: ghcr.io/blackvlex/program_engineering@sha256:d51022c911f144e3f28f40ff7005c2d5cf17771661d3201933c3f21bd01f13d7
CI: https://github.com/BlackVlex/program_engineering/actions/runs/51453733533
Ревизия: 141a1b2bc1a2413b812fc4ef818f05a157f1e9ab. Smoke PASS.

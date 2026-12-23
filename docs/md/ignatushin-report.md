# Индивидуальный отчёт: Игнатушин Владимир
**Учётная запись:** @Vovangg
**Роль:** Аналитик данных
**Дисциплина:** Проектирование программных систем
**Практическое задание:** ПЗ №4

## 1. Выполненная часть работы
В рамках практического задания №4 мной был выполнен следующий объём работ:
1. Анализ данных: обработка ответов интервью с заказчиком, структурирование функциональных (ФТ) и нефункциональных (НФТ) требований.
2. Перенос и форматирование вариантов использования в Markdown:
   - UC-03 «Использование карты»;
   - UC-06 «Разбивка нового лагеря при захвате провинции».
3. Подготовка индивидуального отчёта в форматах `.md` и `.docx` с последующей сверкой содержимого обеих версий.

## 2. Связь с функциональными требованиями
Выполненная работа соотносится со следующими функциональными требованиями проекта:
- **ФТ-07:** Разбивка нового лагеря при захвате новой провинции. Обеспечивается описание механики прогрессии: каждая новая территория становится опорным пунктом для дальнейших действий. Вариант использования UC-06 детализирует этот процесс.
- **ФТ-08:** Использование карты (только Япония). Обеспечивается описание просмотра местности, навигации, отметок войск/лагерей/рынков/ресурсов, разведки и стратегического планирования. Вариант использования UC-03 описывает взаимодействие игрока с картой.

## 3. Размещённые файлы
| Файл | Назначение |
| --- | --- |
| `docs/md/ignatushin-report.md` | Рабочая Markdown-версия индивидуального отчёта |
| `docs/doc/ignatushin-report.docx` | Итоговая Word-версия для сдачи |

## 4. Проверка и вклад в команду
- Проведена проверка структуры репозитория на соответствие шаблону ПЗ №4.
- Проанализированы данные интервью, ответы структурированы в требования.
- Подготовлены и оформлены варианты использования UC-03 и UC-06.
- Word-версия отчёта сверена с Markdown-версией перед фиксацией коммита.

## 5. Варианты использования

### Вариант использования 3. «Использование карты»
**Разработчик:** Игнатушин Владимир.
**Согласовано с:** Храмов Д.Э.

**Описание:**
Игрок открывает карту для просмотра местности, навигации, разведки и стратегического планирования. Карта ограничена территорией Японии.

**Действующие лица:**
Игрок (офицер бразильской армии), Система.

**Предусловия:**
Игрок находится в игре, карта доступна для открытия.

**Основной поток:**
1. Игрок открывает карту.
2. Система отображает территорию Японии с отметками.
3. Игрок просматривает местность и навигацию.
4. Игрок видит отметки войск, лагерей, рынков и ресурсов.
5. Игрок запрашивает разведданные о противнике.
6. Система отображает данные разведки.
7. Игрок планирует атаку, оборону или торговлю.

**Альтернативные потоки:**
А1. Нет разведданных о противнике - система показывает сообщение «данные отсутствуют», игрок отправляет разведку.
А2. Игрок пытается выйти за пределы Японии - система блокирует навигацию и показывает сообщение об ограничении.

**Постусловия:**
Карта закрыта или игрок перешёл к действию (атака/оборона/торговля). Состояние отмеченных объектов актуально.

---

### Вариант использования 6. «Разбивка нового лагеря при захвате провинции»
**Разработчик:** Игнатушин Владимир.
**Согласовано с:** Храмов Д.Э.

**Описание:**
При захвате новой провинции игрок получает возможность разбить там новый лагерь как опорный пункт для дальнейших действий.

**Действующие лица:**
Игрок, Система.

**Предусловия:**
Провинция захвачена игроком. У игрока есть ресурсы для разбивки лагеря (если это требуется по балансу).

**Основной поток:**
1. Система фиксирует захват провинции.
2. Система предлагает разбить новый лагерь.
3. Игрок подтверждает размещение лагеря.
4. Система проверяет доступность места и ресурсов.
5. Система размещает лагерь и отмечает его на карте.
6. Система обновляет прогрессию: провинция становится опорным пунктом.

**Альтернативные потоки:**
А1. Недостаточно ресурсов - система сообщает об этом, игрок откладывает разбивку.
А2. Игрок отказывается от лагеря - провинция остаётся без опорного пункта.

**Постусловия:**
Лагерь разбит, провинция закреплена за игроком, карта обновлена.

# ПЗ №7. Перекрёстное тестирование

Участник: Игнатушин Владимир. Объект проверки: модуль перехвата и грабежа караванов Панкратова Ивана, ФТ-05 / UC-04. Дата финальной проверки: 2026-12-23T22:57:28+03:00.

## Исходный прогон и вклад

Подготовлены 11 тест-кейсов TC-RAID-01..11, включая основной сценарий, альтернативы, граничные значения охраны и ошибки ввода. Проверена исходная версия `7267419f1f2116b6f82cbfc27521ab9cc6e01dda`. Результат: 8 Passed, 2 Failed, 1 Blocked. Зафиксированы BUG-01 (повторный грабёж ID) и BUG-02 (недопустимый флаг засады). Оба воспроизведены и зарегистрированы в GitHub: [Issue #17](https://github.com/BlackVlex/program_engineering/issues/17), [Issue #18](https://github.com/BlackVlex/program_engineering/issues/18). Исходные материалы вошли в [PR #15](https://github.com/BlackVlex/program_engineering/pull/15), коммит `34716ab85f01d8a6b58707f73f278acd526760c2`.

Тест-кейсы: [ignatushin.md](../../tests/manual/test-cases/ignatushin.md). [Исходный журнал](../../tests/manual/test-results/ignatushin-run-01.md). [BUG-01](../../tests/manual/bug-reports/BUG-01.md), [BUG-02](../../tests/manual/bug-reports/BUG-02.md).

## Подтверждение исправлений и регрессия

Разработчик Панкратов исправил оба дефекта в [коммите ac57fac](https://github.com/BlackVlex/program_engineering/commit/ac57fac8557ec14be5dcaa81dfbdacff33b938b2), [PR #19](https://github.com/BlackVlex/program_engineering/pull/19). На локальной версии `9a889007e979b7690499b758e6c149be86e50c62` выполнены 10 доступных проверок: 10 Passed. Сопоставление Git показало полное совпадение исходников `modules` и `projects/src` с актуальной опубликованной версией `a55fc71c7e22e52b9000b3259edfe131cfdcbc6d`. Поэтому полный локальный регрессионный журнал сохранён с его реальной версией.

На опубликованной версии выполнено ещё три целевых проверки: TC-RAID-08 и TC-RAID-09 (retest), TC-RAID-01 (regression). Все 3 Passed. Повторный грабёж блокируется, некорректный флаг не запускает бой, основной перехват даёт 3 железа. TC-RAID-10 остаётся Blocked: выбор действия в засаде не реализован. [Полный локальный прогон 02](../../tests/manual/test-results/ignatushin-run-02.md), [целевой прогон 03](../../tests/manual/test-results/ignatushin-run-03.md).

Оба дефекта подтверждены как устранённые (Verified); ссылки на фактическое состояние Issues приведены выше. Первоначальные Failed сохраняются.

## Взаимная проверка и публикация

Техническая проверка [PR #14](https://github.com/BlackVlex/program_engineering/pull/14) Панкратова: 10 доступных тестов Passed, обмен Blocked. Исходные кейсы и журналы корректны; при просмотре зафиксированы уточнения к предусловиям и дублирующему входу 41. Проверен дифф [PR #19](https://github.com/BlackVlex/program_engineering/pull/19) и [PR #20](https://github.com/BlackVlex/program_engineering/pull/20): исправления совпадают с локально проверенным исходным кодом, индивидуальный журнал торговли содержит 10 Passed с хешем локальной версии `9a889007e979b7690499b758e6c149be86e50c62`, идентичной опубликованному коду. Указанная версия не подменена фактическим удалённым хешем. Официальное одобрение Review для просмотренных PR в GitHub API не обнаружено; техническая проверка проведена ИИ-помощником, личное Review и ручное подтверждение остаются отдельными действиями участника.

Для ПЗ №8 подходят проверки основного перехвата, сильной и минимальной охраны, пустого груза, повторного ID и неверного флага засады. Обнаруженные дефекты используются как регрессионные автотесты.

# ПЗ №8. Автоматизированное тестирование и CI

Участник: Игнатушин Владимир. Объект проверки: Перехват каравана Панкратова. Связь: ФТ-05, UC-04, TC-RAID-01..09,11.

Исходная локальная база ПЗ7 `ebf59354a0eac9dd39f3afe78daba6c3399b8649`. Среда: Python 3.12.5, pytest 9.0.2, Windows, новые фикстуры для каждого теста. Проверенная версия `ceedd35c8ef9aca4e67aee128036579549694270`. Собственный файл `tests/automated/test_caravan.py`; локальный коммит `c80babbcf9985f7ee2c3e443db5d517272185644`.

Успех, отступление, оба исхода засады, границы охраны, пустой груз, неизвестный ресурс, повторный ID и ошибочный флаг. BUG-01 и BUG-02 обнаруживаются на исходном модуле (оба Failed), проходят на исправленном. Дополнительно подготовлен командный интеграционный тест TC-E2E-01: 1 Passed, общий инвентарь, продажа и разведка.

Результат своего файла на 2026-12-23: 10 Passed, 0 Failed. Полный набор команды: 37 Passed. Журнал: tests/automated/results/ignatushin.txt. Матрица исходных TC: tests/automated/coverage.md. Нереализованные альтернативы из ПЗ7 остаются Blocked, в автотесты не добавлены заглушки.

Назначенный независимый проверяющий: Суркин Илья. Ссылки на реальные проверки и коммиты приведены ниже. Реальная локальная проверка выполнена ИИ-помощником, личное PR Review ожидает участников. На момент локальной подготовки GitHub Actions и защита ветки ещё не выполнялись.

Интеграционный коммит `927903c69304b30280bd4ade28b9fc0b5ed34027`. Проверен настоящий app.main и три модуля; локальный журнал integration.txt.

План публикации: автотесты караванов и интеграционный тест включаются в один PR feature/pz8-raid-tests. Отчёт и фактический журнал добавляются в тот же PR. Игнатушин также публикует готовые три workflow CI отдельным PR feature/ci-setup и проверяет демонстрацию Панкратова. Регрессия старых дефектов уже доказана локальным журналом, повторять ручные TC ПЗ7 не требуется.

## Фактический результат публикации

Коммит автотестов: https://github.com/BlackVlex/program_engineering/commit/d82f3fdb86ec7afc157d4d5ac412f1d0df71c17b. Локальная проверка: ============================= 37 passed in 0.36s ==============================.

Проверенный чужой PR: https://github.com/BlackVlex/program_engineering/pull/24.

Одобрение от моего аккаунта на GitHub: не обнаружено; факт личного ревью требует подтверждения.

# ПЗ №9. Контейнеризация и доставка

Участник: Игнатушин Владимир (Vovangg).

Dockerfile.test и Docker delivery workflow. Реальные 37 passed, exit 0. Сборка, smoke, проверенный TAR, передача между job, публикация по SHA и digest предусмотрены workflow. Проверяет feature/pz9-runtime и docs/pz9-delivery.

Локальные результаты получены при подготовке задания. Личное ревью, удалённые ссылки, CI и фактические результаты публикации будут добавлены после выполнения этапов.

Кандидат 01b54ef3277e66310451d2fa2ce1c82a9b4078eb. pytest exit 0.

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

# ПЗ №9. Контейнеризация и доставка

## Цель и исходные условия

Команда: Панкратов Иван (26ivanP), Игнатушин Владимир (Vovangg), Суркин Илья (BlackVlex). Исходная подготовленная локальная версия ПЗ8: 94edde2, 37 проверок. Реальная main и финальные CI ПЗ8 подлежат проверке перед публикацией. Docker Engine 29.10.2, Desktop 4.103.0, Windows amd64 / Linux amd64, Compose v5.8.1. hello-world выполнен успешно.

## Выполнение заданий 1-16

1. Docker установлен, проверены клиент, сервер и hello-world. Журналы docker-version.txt, hello-world.txt.
2. Зафиксирована исходная версия, архитектура, роли и критерии: воспроизводимая сборка, 37 зелёных тестов, smoke, доставка по digest.
3. Отдельный учебный HTTP-пример: /health отвечает 200, неизвестный путь 404; тестовый контейнер 2 passed. Учебная часть хранится отдельно от CLI.
4. Runtime Dockerfile и .dockerignore используют Python 3.12-slim, /app, appuser, список зависимостей стандартной библиотеки.
5. Рабочий образ собран и проверен. ID sha256:19777ab4d71d019537970a7c16c7cbb93739ed273db6c94d067543d72eb0c937. Smoke проверяет настоящие функции приложения.
6. Диагностика: create, start, ps, inspect, logs, контролируемый отказ с кодом 7, повторный запуск, удаление контейнера. Результат PASS.
7. Постоянное хранилище не требуется: состояние в памяти, завершение сбрасывает инвентарь. Том не нужен.
8. Docker Compose не применяется: один CLI-процесс, подключаемых сервисов нет.
9. Dockerfile.test запускает реальные тесты проекта. Результат 37 passed, exit 0.
10. Сохранены три workflow ПЗ8, добавлен Docker delivery, job verify-image и publish. PR выполняет Docker test и smoke.
11. Publish зависит от verify-image, исполняется только на push main, получает проверенный TAR, публикует тег sha-<SHA> и сохраняет digest. Remote CI ожидает публикации.
12. Для main предусмотрены обязательные quality и verify-image, независимый review. Фактические настройки и ссылки добавляются владельцем после появления check.
13. Контролируемый отказ: в отдельной ветке ожидаемое значение 1030 изменено на 1031. 1 failed, 36 passed, код 1. После восстановления тем же тестовым образом нового коммита: 37 passed, код 0. Локальные коммиты 03b613a и 707eb61, diff пуст, демонстрация не интегрирована. Удалённый PR требуется закрыть без merge.
14. Переносимость: локальный TAR 43 345 920 байт, SHA256 A36262EC503927C1FB6B5C88BF2CDB54E4759BF0D6A65A7ED8A865FE8226BB5B. docker load и smoke успешны на той же машине. Независимая проверка Ильёй после GHCR или получения проверенного CI-артефакта ожидается.
15. Серверный деплой не применяется к данному интерактивному CLI; запуск доставленного образа на другом Docker Engine является целевой доставкой.
16. Обновлены инструкции, общий и индивидуальные отчёты, план публикации. Реальные логи расположены в tests/container/results/local.

## Особенность локального прогона

Первый smoke на Windows завершился ошибкой: текстовый pipe CRLF оставлял CR в имени ресурса. Проверочный скрипт передаёт UTF-8 bytes с LF. После исправления smoke и диагностика успешны. Исходный журнал runtime-smoke-initial.txt сохранён. Код приложения не изменялся.

## Порядок PR и независимый контроль

1. Панкратов: feature/pz9-runtime, проверяет Игнатушин.
2. Игнатушин: feature/pz9-tests, проверяет Панкратов.
3. Игнатушин: feature/docker-delivery, проверяет Суркин. После merge владелец добавляет verify-image к обязательному quality.
4. Панкратов: feature/pz9-failure-demo, проверяет Суркин. Красный и зелёный коммиты, PR закрыть без merge.
5. Суркин: docs/pz9-delivery, проверяет Игнатушин. Фактическое получение проверенного образа.
6. Суркин: docs/pz9-final, проверяет Панкратов. Общий отчёт, инструкции и подтверждения.

Локальные результаты действительны для подготовленного снимка. GitHub Actions, GHCR, настройки защиты, фактическое ревью и доставка на другую машину ожидают действий участников. Ссылки и digest фиксируются по реально полученным результатам.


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

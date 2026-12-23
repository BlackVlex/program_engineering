# Контейнеризация реального приложения

Приложение Python 3.12: меню, карта и разведка, рынок, перехват каравана. Вход осуществляется через stdin, выход через stdout/stderr. Состояние общего инвентаря находится в памяти процесса, после выхода сбрасывается. Открытые порты, сетевые сервисы, БД, постоянные тома и Compose не требуются. Серверное развёртывание не применяется. Доставка означает получение переносимого OCI-образа и запуск CLI на другом Docker Engine.

## Запуск из корня

```sh
docker build -t pz9-app:local .
docker run --rm -it pz9-app:local
python tests/container/smoke_runtime.py pz9-app:local
python tests/container/diagnostics.py pz9-app:local
docker build -f Dockerfile.test -t pz9-tests:local .
docker run --rm pz9-tests:local
```

Dockerfile использует python:3.12-slim, рабочий каталог /app, стандартную библиотеку, непривилегированного appuser, CMD запускающего projects/src/app.py. Dockerfile.test устанавливает закреплённые dev-зависимости, исполняет полный pytest. .dockerignore исключает локальные данные, отчёты, кэш и секреты. Код модулей не менялся.

## CI/CD

PR в main -> quality (ПЗ8) + verify-image (Docker tests, build, smoke). После независимого review и двух обязательных зелёных проверок merge -> push main -> verify-image -> сохранение проверенного образа TAR -> отдельный publish с packages:write -> GHCR, тег sha-<полный SHA> и digest. Publish использует тот же проверенный образ через артефакт. На PR публикация отключена. Токен передаётся через stdin, не записывается в исходники.

Получатель скачивает образ по digest, сверяет org.opencontainers.image.revision с SHA запуска и выполняет smoke. При недоступности GHCR используется TAR проверенного образа из артефакта Actions. Команды для локальной альтернативы:

```sh
docker save -o pz9-app.tar pz9-app:local
docker load -i pz9-app.tar
python tests/container/smoke_runtime.py pz9-app:local
```

Диагностика: docker ps -a, inspect, logs, restart или повторный start, rm. Скрипт diagnostics проверяет код 7 контролируемого отказа и повторный запуск. При ошибке CI публикация заблокирована; исправление делается отдельным коммитом. Возврат к предыдущему релизу возможен запуском сохранённого digest. Не передавать секреты в аргументах сборки и образе.

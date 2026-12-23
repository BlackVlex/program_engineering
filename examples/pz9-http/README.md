# Учебный HTTP-пример ПЗ №9

Отдельный от командного CLI-проекта. `docker build -t pz9-http:local .` и `docker run --rm -p 127.0.0.1:8000:8000 pz9-http:local`. На /health ожидается 200 ok, на /unknown 404 not found. Для тестов `docker build -f Dockerfile.test -t pz9-http-tests:local .` и `docker run --rm pz9-http-tests:local`. При завершении интерактивного запуска Ctrl+C. В сети сервиса нет постоянного состояния и БД.

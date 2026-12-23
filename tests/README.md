# Тестирование (QA)

В данном каталоге будут размещаться все материалы, связанные с тестированием проекта.

## Текущий этап
На данный момент структура каталога создана. Исходные тесты будут добавляться по мере разработки программного кода основного приложения.

## ПЗ №8: автоматизированные проверки

- `automated/test_map.py` - карта и разведка, Суркин Илья.
- `automated/test_trading.py` - торговля ресурсами, Панкратов Иван.
- `automated/test_caravan.py` - перехват каравана, Игнатушин Владимир.
- `automated/test_integration.py` - взаимодействие модулей через общее меню.
- [Связь с ручными TC](automated/coverage.md), [ревью](automated/review.md), [журнал CI](automated/ci-log.md), [фактические локальные логи](automated/results/).

Из корня репозитория в PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m pytest -m smoke -q
.venv\Scripts\python.exe -m pytest -m "not smoke" -q
.venv\Scripts\python.exe -m pytest -m integration -v
.venv\Scripts\python.exe -m pytest --collect-only -q
```

Linux/macOS: `python -m venv .venv`, `.venv/bin/python -m pip install -r requirements-dev.txt`; остальные команды выполняются `.venv/bin/python` вместо Windows-пути. Требуется Python 3.12 для совпадения с CI, приложение совместимо с 3.10+; pytest 9.0.2 установлен при проверке на 3.12.5.

Тесты загружают реальный код из modules и projects по путям относительно корня. Каждый случай получает новую фикстуру или свежий сеанс, CLI проверяется контролируемым вводом, нет сети, БД или реальных пользователей. Маркеры зарегистрированы в pytest.ini. Smoke: три критичных проверки. Feature: остальные проверки. Integration: настоящий вызов app.main, общий инвентарь и результат разведки. Полный набор содержит 37 случаев.

CI: workflow Feature tests (push feature/**), PR quality (PR в main), Smoke main (push main). Перед merge нужен успешный quality и независимый Review; журнал показывает текущие фактические результаты и состояние публикации.

## ПЗ №9. Контейнерные тесты

[Запуск, диагностика и журналы](container/README.md). Dockerfile.test проверяет те же 37 тестов, что и ПЗ8.

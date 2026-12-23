"""Командный TC-E2E-01: взаимодействие реальных модулей через app.main."""
from pathlib import Path
from runpy import run_path

import pytest

APP = Path(__file__).resolve().parents[2] / "projects/src/app.py"


@pytest.mark.integration
def test_raid_sell_shared_inventory_and_scouting(monkeypatch, capsys):
    # Arrange: общий компонент создаёт свежие Market и Raid.
    inputs = iter([
        "3", "raid", "7", "5", "10", "1", "железо", "3", "n", "exit",
        "2", "sell", "железо", "2", "exit", "3", "exit",
        "1", "72", "34", "разведка", "0",
    ])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))
    app = run_path(str(APP))
    # Act: реальные вызовы через меню с общим инвентарём.
    app["main"]()
    output = capsys.readouterr().out
    # Assert: промежуточные и итоговые наблюдаемые состояния по TC-E2E-01.
    assert "Победа! Потери: 3 юнитов." in output
    assert "Захвачено: {'Железо': 3}. Снабжение противника -6." in output
    assert "Инвентарь: {'Дерево': 10, 'Еда': 50, 'Железо': 3}" in output
    assert "Успешно продано 2 ед. 'Железо'. Получено 50 монет." in output
    assert "Валюта: 1050 монет" in output
    assert "Инвентарь: {'Дерево': 10, 'Еда': 50, 'Железо': 1}" in output
    assert "Ресурсы: {'Дерево': 10, 'Еда': 50, 'Железо': 1}" in output
    assert "Кол-во: 47" in output
    assert "Снабжение противника: 94" in output
    assert "Данные: {'enemy_troops': 150, 'type': 'пехота', 'camp': True}" in output

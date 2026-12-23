"""ФТ-08, UC-03, SD-03; Игнатушин разработал модуль, Суркин тестирует."""
from pathlib import Path
from runpy import run_path

import pytest

MODULE = Path(__file__).resolve().parents[2] / "modules/map-scouting/main.py"


@pytest.fixture
def get_map_data():
    return run_path(str(MODULE))["get_map_data"]


@pytest.mark.parametrize(
    "x,y", [(0, 50), (1, 50), (99, 50), (100, 50), (50, 0), (50, 1), (50, 99), (50, 100)],
    ids=["TC-MAP-01", "TC-MAP-02", "TC-MAP-03", "TC-MAP-04", "TC-MAP-07", "TC-MAP-08", "TC-MAP-09", "TC-MAP-10"],
)
def test_inspection_boundaries(get_map_data, x, y):
    result = get_map_data(x, y, "осмотр")
    assert result["status"] == "success"
    assert result["data"] == {"terrain": "равнина", "resources": "железо", "market": False}


@pytest.mark.parametrize(
    "x,y", [(-1, 50), (101, 50), (50, -1), (50, 101)],
    ids=["TC-MAP-05", "TC-MAP-06", "TC-MAP-11", "TC-MAP-12"],
)
def test_outside_japan(get_map_data, x, y):
    result = get_map_data(x, y, "осмотр")
    assert result["status"] == "error"
    assert "пределы Японии" in result["message"]
    assert "data" not in result


@pytest.mark.smoke
def test_reconnaissance(get_map_data):
    # TC-MAP-13: Arrange, Act, Assert.
    result = get_map_data(72, 34, "разведка")
    assert result["status"] == "success"
    assert result["data"] == {"enemy_troops": 150, "type": "пехота", "camp": True}


def test_no_reconnaissance(get_map_data):
    # TC-MAP-14
    result = get_map_data(50, 34, "разведка")
    assert result["status"] == "error"
    assert "Отправьте разведку" in result["message"]
    assert "data" not in result


def test_noninteger_coordinates(monkeypatch, capsys):
    # TC-MAP-15: проверка публичного консольного обработчика.
    inputs = iter(["abc", "34"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))
    run_path(str(MODULE))["main"]()
    assert "Координаты должны быть целыми числами" in capsys.readouterr().out


def test_unknown_action(get_map_data):
    # TC-MAP-16
    result = get_map_data(72, 34, "переход")
    assert result["status"] == "error"
    assert "Неизвестный тип запроса" in result["message"]
    assert "data" not in result

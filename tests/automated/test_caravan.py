"""ФТ-05, UC-04; тестирует Игнатушин Владимир."""
from pathlib import Path
from runpy import run_path

import pytest

MODULE = Path(__file__).resolve().parents[2] / "modules/caravan-raid/main.py"


@pytest.fixture
def raid_module():
    return run_path(str(MODULE))


@pytest.fixture
def raid(raid_module):
    return raid_module["Raid"]()


def caravan(raid_module, caravan_id=7, count=5, power=10, cargo=None, ambush=False):
    if cargo is None:
        cargo = {"Железо": 3}
    return raid_module["Caravan"](caravan_id, "Римская охрана", count, power, cargo, ambush)


@pytest.mark.smoke
def test_successful_raid(raid_module, raid):
    # TC-RAID-01
    target = caravan(raid_module)
    assert raid.raid(target) == "success"
    assert target.looted is True
    assert raid.unit_count == 47
    assert raid.resources == {"Дерево": 0, "Еда": 0, "Железо": 3}
    assert raid.enemy_supply == 94


def test_retreat(raid_module, raid):
    # TC-RAID-02
    assert raid.raid(caravan(raid_module, count=91)) == "retreat"
    assert raid.unit_count == 50
    assert raid.resources == {"Дерево": 0, "Еда": 0, "Железо": 0}
    assert raid.enemy_supply == 100


def test_ambush_defeat(raid_module, raid):
    # TC-RAID-03
    assert raid.raid(caravan(raid_module, count=50, ambush=True)) == "ambush_defeat"
    assert raid.unit_count == 15
    assert raid.resources["Железо"] == 0
    assert raid.enemy_supply == 100


def test_ambush_victory(raid_module, raid, capsys):
    # TC-RAID-04
    assert raid.raid(caravan(raid_module, ambush=True)) == "success"
    assert "Засада!" in capsys.readouterr().out
    assert raid.resources["Железо"] == 3
    assert raid.enemy_supply == 94


@pytest.mark.parametrize("count,power,expected,iron,supply", [
    (0, 10, "no_attack", 0, 100), (1, 1, "success", 1, 98),
], ids=["TC-RAID-05", "TC-RAID-06"])
def test_guard_count_boundary(raid_module, raid, count, power, expected, iron, supply):
    assert raid.raid(caravan(raid_module, count=count, power=power, cargo={"Железо": 1})) == expected
    assert raid.resources["Железо"] == iron
    assert raid.enemy_supply == supply


def test_empty_cargo(raid_module, raid):
    # TC-RAID-07
    assert raid.raid(caravan(raid_module, cargo={})) == "no_attack"
    assert raid.unit_count == 50
    assert raid.resources["Железо"] == 0
    assert raid.enemy_supply == 100


def test_duplicate_caravan_id(raid_module, raid):
    # TC-RAID-08 / BUG-01: новый объект с уже разграбленным ID в том же сеансе.
    assert raid.raid(caravan(raid_module)) == "success"
    assert raid.raid(caravan(raid_module)) == "no_attack"
    assert raid.unit_count == 47
    assert raid.resources["Железо"] == 3
    assert raid.enemy_supply == 94


def test_invalid_ambush_flag(raid_module, raid, monkeypatch, capsys):
    # TC-RAID-09 / BUG-02
    inputs = iter(["raid", "7", "5", "10", "1", "железо", "3", "x", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))
    raid_module["main"](raid)
    assert "Введите y или n" in capsys.readouterr().out
    assert raid.unit_count == 50
    assert raid.resources["Железо"] == 0
    assert raid.enemy_supply == 100


def test_unknown_cargo(raid_module, raid, monkeypatch, capsys):
    # TC-RAID-11
    inputs = iter(["raid", "7", "5", "10", "1", "камень", "2", "n", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))
    raid_module["main"](raid)
    assert "неизвестный ресурс" in capsys.readouterr().out
    assert raid.unit_count == 50
    assert raid.resources == {"Дерево": 0, "Еда": 0, "Железо": 0}
    assert raid.enemy_supply == 100

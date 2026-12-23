"""ФТ-04, UC-02, SD-02; тестирует Панкратов Иван."""
from pathlib import Path
from runpy import run_path

import pytest

MODULE = Path(__file__).resolve().parents[2] / "modules/resource-trading/main.py"


@pytest.fixture
def market():
    return run_path(str(MODULE))["Market"]()


@pytest.mark.smoke
def test_buy_success(market):
    # TC-TR-01
    market.buy_resource("Железо", 2)
    assert market.currency == 950
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": 2}


def test_insufficient_currency(market, capsys):
    # TC-TR-02
    market.buy_resource("Железо", 41)
    assert market.currency == 1000
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": 0}
    assert "Недостаточно валюты" in capsys.readouterr().out


def test_sell_success(market):
    # TC-TR-03
    market.sell_resource("Дерево", 3)
    assert market.currency == 1030
    assert market.inventory == {"Дерево": 7, "Еда": 50, "Железо": 0}


def test_sell_more_than_inventory(market, capsys):
    # TC-TR-04
    market.sell_resource("Дерево", 11)
    assert market.currency == 1000
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": 0}
    assert "У вас нет 11" in capsys.readouterr().out


def test_zero_quantity_cli(market, monkeypatch, capsys):
    # TC-TR-05: main валидирует количество перед вызовом метода Market.
    inputs = iter(["buy", "железо", "0", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))
    run_path(str(MODULE))["main"](market)
    assert market.currency == 1000
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": 0}
    assert "положительное число" in capsys.readouterr().out


@pytest.mark.parametrize(
    "quantity,currency,iron", [(1, 975, 1), (39, 25, 39), (40, 0, 40), (41, 1000, 0)],
    ids=["TC-TR-06", "TC-TR-07", "TC-TR-08", "TC-TR-09"],
)
def test_buy_boundaries(market, quantity, currency, iron):
    market.buy_resource("Железо", quantity)
    assert market.currency == currency
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": iron}


def test_unknown_resource(market, capsys):
    # TC-TR-10
    market.buy_resource("Камень", 1)
    assert market.currency == 1000
    assert market.inventory == {"Дерево": 10, "Еда": 50, "Железо": 0}
    assert "не продается" in capsys.readouterr().out

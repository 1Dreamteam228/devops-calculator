"""Тести класів калькулятора."""

from decimal import Decimal

import pytest

from calculator.engine import create_calculator
from calculator.interfaces import IOperation


@pytest.mark.parametrize(
    ("a", "symbol", "b", "expected"),
    [
        ("2", "+", "3", "5"),
        ("0.1", "+", "0.2", "0.3"),
        ("2", "-", "5", "-3"),
        ("4", "*", "2.5", "10"),
        ("9", "/", "2", "4.5"),
    ],
)
def test_basic_operations(a, symbol, b, expected):
    result = create_calculator().calculate(Decimal(a), symbol, Decimal(b))
    assert result == Decimal(expected)


def test_division_by_zero():
    with pytest.raises(ValueError, match="нуль"):
        create_calculator().calculate(Decimal(1), "/", Decimal(0))


def test_unknown_operation():
    with pytest.raises(ValueError, match="Невідома"):
        create_calculator().calculate(Decimal(1), "%", Decimal(1))


def test_interface_cannot_be_created():
    with pytest.raises(TypeError):
        IOperation()

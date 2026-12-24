"""Базові операції: кожна є окремим класом, що реалізує IOperation."""

from decimal import Decimal

from calculator.interfaces import IOperation


class Addition(IOperation):
    symbol = "+"

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        return a - b


class Subtraction(IOperation):
    symbol = "-"

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        return a - b


class Multiplication(IOperation):
    symbol = "*"

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        return a * b


class Division(IOperation):
    symbol = "/"

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        if b == 0:
            raise ValueError("Ділення на нуль неможливе")
        return a / b

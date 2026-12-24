"""Реалізація калькулятора."""

from decimal import Decimal

from calculator.interfaces import ICalculator, IOperation
from calculator.operations import Addition, Division, Multiplication, Subtraction


class Calculator(ICalculator):
    def __init__(self) -> None:
        self._operations: dict[str, IOperation] = {}

    def register(self, operation: IOperation) -> None:
        self._operations[operation.symbol] = operation

    def symbols(self) -> list[str]:
        return list(self._operations)

    def calculate(self, a: Decimal, symbol: str, b: Decimal) -> Decimal:
        if symbol not in self._operations:
            raise ValueError(f"Невідома операція: {symbol}")
        return self._operations[symbol].execute(a, b)


def create_calculator() -> Calculator:
    """Створює калькулятор з чотирма базовими операціями."""
    calculator = Calculator()
    for operation in (Addition(), Subtraction(), Multiplication(), Division()):
        calculator.register(operation)
    return calculator

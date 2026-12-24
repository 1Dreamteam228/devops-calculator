"""Інтерфейси калькулятора. Описує тімлід, реалізують програмісти."""

from abc import ABC, abstractmethod
from decimal import Decimal


class IOperation(ABC):
    """Одна арифметична операція над двома числами."""

    @property
    @abstractmethod
    def symbol(self) -> str:
        """Знак операції, наприклад "+"."""

    @abstractmethod
    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """Повертає результат операції."""


class ICalculator(ABC):
    """Калькулятор, який знає набір операцій і виконує їх за знаком."""

    @abstractmethod
    def register(self, operation: IOperation) -> None:
        """Додає операцію до калькулятора."""

    @abstractmethod
    def symbols(self) -> list[str]:
        """Повертає знаки доступних операцій."""

    @abstractmethod
    def calculate(self, a: Decimal, symbol: str, b: Decimal) -> Decimal:
        """Виконує операцію з указаним знаком."""

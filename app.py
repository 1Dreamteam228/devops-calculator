"""Веб-інтерфейс калькулятора."""

import os
from decimal import Decimal, DecimalException

from flask import Flask, render_template, request

from calculator.engine import create_calculator

TITLE = "Калькулятор DevOps + Argo CD"
VERSION = os.environ.get("APP_VERSION", "dev")

app = Flask(__name__)
calculator = create_calculator()


def parse_number(text: str) -> Decimal:
    """Перетворює введений текст на число, кома також дозволена."""
    try:
        number = Decimal(text.strip().replace(",", "."))
    except DecimalException:
        raise ValueError("Введіть коректні числа") from None
    if not number.is_finite():
        raise ValueError("Введіть коректні числа")
    return number


@app.get("/")
def index():
    a = request.args.get("a", "")
    b = request.args.get("b", "")
    symbol = request.args.get("op", "+")
    result = error = None

    if "a" in request.args or "b" in request.args:
        try:
            value = calculator.calculate(parse_number(a), symbol, parse_number(b))
            result = f"{value:.10g}"
        except ValueError as exc:
            error = str(exc)
        except DecimalException:
            error = "Результат виходить за допустимі межі"

    return render_template(
        "index.html",
        title=TITLE,
        version=VERSION,
        symbols=calculator.symbols(),
        a=a,
        b=b,
        op=symbol,
        result=result,
        error=error,
    )


@app.get("/health")
def health():
    """Перевірка стану для Docker і Kubernetes."""
    return {"status": "ok", "version": VERSION}


if __name__ == "__main__":
    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", "5000")),
    )

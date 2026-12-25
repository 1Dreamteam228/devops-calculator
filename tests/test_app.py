"""Тести веб-інтерфейсу."""

import pytest

from app import app


@pytest.fixture
def client():
    return app.test_client()


def get_page(client, a, op, b):
    response = client.get("/", query_string={"a": a, "op": op, "b": b})
    assert response.status_code == 200
    return response.get_data(as_text=True)


def test_empty_page(client):
    page = client.get("/").get_data(as_text=True)
    assert "Результат" not in page


def test_result_with_comma(client):
    assert "Результат: 4" in get_page(client, "1,5", "+", "2.5")


def test_division_by_zero_message(client):
    assert "Ділення на нуль неможливе" in get_page(client, "1", "/", "0")


@pytest.mark.parametrize("value", ["abc", "", "NaN", "Infinity"])
def test_wrong_number_message(client, value):
    assert "Введіть коректні числа" in get_page(client, value, "+", "1")


def test_overflow_message(client):
    assert "допустимі межі" in get_page(client, "1e999999", "*", "1e999999")


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok", "version": "dev"}


def test_page_shows_version(client):
    assert "Версія: dev" in client.get("/").get_data(as_text=True)

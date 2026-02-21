"""Пример тестов для функций из main.py."""
import pytest
import requests
from config import BASE_URL

from main import add  # Импортируем функцию add из основного модуля, чтобы проверить её в тесте.

# Имя функции должно начинаться с test_ — тогда pytest найдёт и запустит этот тест.
def test_add_positive_numbers() -> None:
    """Проверяет сложение двух положительных чисел."""
    assert add(3, 3) == 6  # assert проверяет: если выражение ложно, тест падает с ошибкой.


def test_create_store_order():
    request_body = {
        "id": 10,
        "petId": 198772,
        "quantity": 7,
        "shipDate": "2026-02-20T00:01:37.719Z",
        "status": "approved",
        "complete": True
    }

    response = requests.post(
        url=f"{BASE_URL}/store/order",
        json=request_body
    )

    response_json = response.json()

    assert response.status_code == 200
    assert response_json["id"] == 10
    assert response_json["petId"] == 198772
    assert response_json["quantity"] == 7
    assert response_json["status"] == "approved"
    assert response_json["complete"] is True


def test_create_pet():
    request_body = {
        "id": 1,
        "name": "Buddy",
        "status": "available"
    }

    response = requests.post(
        url=f"{BASE_URL}/pet",
        json=request_body
    )

    response_json = response.json()

    assert response.status_code == 200
    assert response_json["id"] == 1
    assert response_json["name"] == "Buddy"
    assert response_json["status"] == "available"
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_by_id():
    """GET /posts/1 – проверка существующего поста"""
    response = requests.get(f"{BASE_URL}/posts/1")

    # Статус-код
    assert response.status_code == 200

    data = response.json()

    # Проверяем структуру
    assert "userId" in data
    assert "id" in data
    assert "title" in data
    assert "body" in data

    # Конкретные значения
    assert data["id"] == 1


def test_create_post():
    """POST /posts – создание поста"""
    payload = {
        "userId": 1,
        "title": "Hello from pytest",
        "body": "This is a pytest post"
    }

    response = requests.post(f"{BASE_URL}/posts", json=payload)

    # Статус-код
    assert response.status_code == 201

    data = response.json()

    # Поля должны быть
    assert "id" in data
    assert "userId" in data
    assert "title" in data
    assert "body" in data

    # Проверяем, что сервер вернул те же данные
    assert data["userId"] == payload["userId"]
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]


def test_update_post():
    """PUT /posts/1 – обновление поста"""
    payload = {
        "userId": 1,
        "title": "Updated title from pytest",
        "body": "Updated body from pytest"
    }

    response = requests.put(f"{BASE_URL}/posts/1", json=payload)

    # Статус-код
    assert response.status_code == 200

    data = response.json()

    # Поля должны быть
    assert "id" in data
    assert "userId" in data
    assert "title" in data
    assert "body" in data

    # Значения должны совпадать с отправленными
    assert data["id"] == 1
    assert data["userId"] == payload["userId"]
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]

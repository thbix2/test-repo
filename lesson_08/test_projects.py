import uuid

import pytest
import requests

from config import BASE_URL, HEADERS


@pytest.fixture(scope="module")
def project_id():
    """Создаёт проект для тестов изменения и получения."""
    response = requests.post(
        f"{BASE_URL}/projects",
        headers=HEADERS,
        json={"title": f"Тестовый проект для урока 8 {uuid.uuid4()}"},
        timeout=15
    )

    assert response.status_code in (200, 201), (
        f"Не удалось создать проект: {response.status_code}, "
        f"{response.text}"
    )

    return response.json()["id"]


def test_create_project_positive():
    """Позитивный тест создания проекта."""
    response = requests.post(
        f"{BASE_URL}/projects",
        headers=HEADERS,
        json={"title": f"Позитивный тест {uuid.uuid4()}"},
        timeout=15
    )

    assert response.status_code in (200, 201)
    assert response.json().get("id")


def test_create_project_negative():
    """Негативный тест создания проекта без названия."""
    response = requests.post(
        f"{BASE_URL}/projects",
        headers=HEADERS,
        json={},
        timeout=15
    )

    assert response.status_code == 400


def test_update_project_positive(project_id):
    """Позитивный тест изменения проекта."""
    response = requests.put(
        f"{BASE_URL}/projects/{project_id}",
        headers=HEADERS,
        json={"title": f"Изменённый проект {uuid.uuid4()}"},
        timeout=15
    )

    assert response.status_code == 200


def test_update_project_negative():
    """Негативный тест изменения несуществующего проекта."""
    response = requests.put(
        f"{BASE_URL}/projects/{uuid.uuid4()}",
        headers=HEADERS,
        json={"title": "Несуществующий проект"},
        timeout=15
    )

    assert response.status_code == 404


def test_get_project_positive(project_id):
    """Позитивный тест получения проекта."""
    response = requests.get(
        f"{BASE_URL}/projects/{project_id}",
        headers=HEADERS,
        timeout=15
    )

    assert response.status_code == 200
    assert response.json().get("id") == project_id


def test_get_project_negative():
    """Негативный тест получения несуществующего проекта."""
    response = requests.get(
        f"{BASE_URL}/projects/{uuid.uuid4()}",
        headers=HEADERS,
        timeout=15
    )

    assert response.status_code == 404

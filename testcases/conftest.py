import pytest
import requests
from faker import Faker

from utils.config import BASE_URL, USERNAME, PASSWORD
from utils.helper import create_teacher, delete_teacher


fake = Faker()


@pytest.fixture
def credentials():
    return {
        "username": USERNAME,
        "password": PASSWORD
    }


@pytest.fixture
def auth_token(credentials):
    response = requests.post(f"{BASE_URL}/login", json=credentials)

    assert response.status_code == 200, "Login failed"
    assert "authToken" in response.json(), "authToken not found in response"

    token = response.json().get("authToken")

    assert token is not None, "Token is None"
    assert token != "", "Token is empty"

    return token


@pytest.fixture
def headers(auth_token):
    return {
        "Authorization": f"Bearer {auth_token}"
    }


@pytest.fixture
def teacher_schema():
    return {
        "_id": str,
        "name": str,
        "email": str,
        "department": str,
        "teacherId": int,
        "designation": str
    }


@pytest.fixture
def teacher_payload():
    return {
        "name": fake.name(),
        "email": fake.email(),
        "department": "CSE",
        "teacherId": fake.random_int(min=1000, max=9999),
        "designation": "Professor"
    }


@pytest.fixture
def updated_teacher_payload():
    return {
        "name": fake.name(),
        "email": fake.email(),
        "department": "BBA",
        "teacherId": fake.random_int(min=1000, max=9999),
        "designation": "Associate Professor"
    }


@pytest.fixture
def created_teacher(headers, teacher_payload):
    response = create_teacher(BASE_URL, teacher_payload, headers)

    assert response.status_code in [200, 201], "Teacher creation failed"

    teacher = response.json()

    assert "_id" in teacher, "Created teacher does not contain _id"

    teacher_id = teacher["_id"]

    yield teacher

    delete_teacher(BASE_URL, teacher_id, headers)
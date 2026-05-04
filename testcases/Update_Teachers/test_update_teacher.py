import requests
import pytest

from utils.config import BASE_URL
from utils.helper import update_teacher, get_teacher_by_id


def test_update_teacher_with_valid_data(headers, created_teacher):
    teacher_id = created_teacher["teacherId"]

    old_name = created_teacher["name"]
    updated_name = old_name + " updated"

    updated_payload = {
        "name": updated_name,
        "email": "updated_" + created_teacher["email"],
        "department": "CSE",
        "designation": "Associate Professor"
    }

    response = update_teacher(
        BASE_URL,
        teacher_id,
        updated_payload,
        headers
    )

    assert response.status_code in [200, 201, 204], f"Update failed: {response.text}"

    get_response = get_teacher_by_id(BASE_URL, teacher_id, headers)

    assert get_response.status_code == 200, f"Get teacher failed: {get_response.text}"

    data = get_response.json()

    assert data["name"] == updated_name
    assert data["email"] == updated_payload["email"]
    assert data["department"] == updated_payload["department"]
    assert data["designation"] == updated_payload["designation"]
    assert data["teacherId"] == teacher_id

    print(f"Teacher name updated successfully from {old_name} to {updated_name}")


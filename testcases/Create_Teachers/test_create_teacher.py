from utils.config import BASE_URL
from utils.helper import create_teacher, get_all_teachers


def test_create_teacher_with_valid_data(headers, teacher_payload):
    response = create_teacher(BASE_URL, teacher_payload, headers)

    assert response.status_code in [200, 201]

    data = response.json()
    print("Created teacher response data:", data)

    assert "_id" in data
    assert data["name"] == teacher_payload["name"]
    assert data["email"] == teacher_payload["email"]
    assert data["department"] == teacher_payload["department"]
    assert data["teacherId"] == teacher_payload["teacherId"]
    assert data["designation"] == teacher_payload["designation"]





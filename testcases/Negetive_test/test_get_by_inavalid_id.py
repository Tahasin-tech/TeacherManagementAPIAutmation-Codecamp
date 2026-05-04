from utils.config import BASE_URL
from utils.helper import get_teacher_by_id


def test_get_teacher_by_invalid_id(headers):
    invalid_teacher_id = 99999999

    response = get_teacher_by_id(BASE_URL, invalid_teacher_id, headers)

    assert response.status_code in [400, 404], \
        f"Expected 400 or 404 for invalid teacher ID, got {response.status_code}. Response: {response.text}"

    print(f"Invalid teacher ID validation passed. Teacher ID {invalid_teacher_id} was not found.")
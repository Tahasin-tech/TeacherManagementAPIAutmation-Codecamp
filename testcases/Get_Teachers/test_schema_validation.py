from utils.config import BASE_URL
from utils.helper import get_all_teachers

def test_get_all_teachers_schema_validation(headers, teacher_schema):
    response = get_all_teachers(BASE_URL, headers)

    assert response.status_code == 200, f"get failed"

    teachers = response.json()

    for teacher in teachers:
        for key, expected_type in teacher_schema.items():
            assert key in teacher, f"{key} not found in teacher object"
            assert type(teacher[key]) == expected_type, \
                f"{key} expected {expected_type}, got {type(teacher[key])}"
            


from utils.config import BASE_URL
from utils.helper import create_teacher, delete_teacher, get_teacher_by_id


def test_delete_teacher_with_valid_id(headers, teacher_payload):
    create_response = create_teacher(BASE_URL, teacher_payload, headers)

    assert create_response.status_code in [200, 201]

    created_teacher = create_response.json()

    assert "teacherId" in created_teacher

    teacher_id = created_teacher["teacherId"]

    delete_response = delete_teacher(BASE_URL, teacher_id, headers)

    assert delete_response.status_code in [200, 204], \
       f"delete failed"
    print(f"Student wiTH id {teacher_id} deleted")

    get_response = get_teacher_by_id(BASE_URL, teacher_id, headers)

    assert get_response.status_code in [400, 404], \
       f" Deleted student still exist"
    print(f"Student with id {teacher_id} no longer exist")






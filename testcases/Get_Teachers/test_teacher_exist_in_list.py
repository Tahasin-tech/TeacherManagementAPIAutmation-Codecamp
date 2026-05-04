from utils.config import BASE_URL
from utils.helper import create_teacher, get_all_teachers


def test_teacher_exist_in_list(headers, teacher_payload):
    post_response = create_teacher(BASE_URL, teacher_payload, headers)

    assert post_response.status_code in [200, 201], \
        f"Teacher creation failed, Response: {post_response.text}"

    get_response = get_all_teachers(BASE_URL, headers)

    assert get_response.status_code == 200, \
        f"Get request failed, Response: {get_response.text}"

    teachers = get_response.json()

    emails = []

    for teacher in teachers:
        emails.append(teacher["email"])

    assert teacher_payload["email"] in emails, \
        "Created teacher email not found in the list"

    print(f"Teacher with email {teacher_payload['email']} already exists in the list")
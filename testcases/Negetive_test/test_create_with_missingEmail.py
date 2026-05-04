from utils.config import BASE_URL
from utils.helper import create_teacher

def test_create_teacher_with_missing_email(headers, teacher_payload):
    teacher_payload.pop("email")

    response = create_teacher(BASE_URL, teacher_payload, headers)

    assert response.status_code in [400, 422], \
        f"Expected bad request for missing email, got {response.status_code}, Response: {response.text}"

    assert response.text is not None
    assert response.text != ""

    print(f"Missing email validation response: {response.text}")
from utils.config import BASE_URL
from utils.helper import create_teacher

def test_create_teacher_without_token(teacher_payload):
    response = create_teacher(BASE_URL, teacher_payload, headers={})

    assert response.status_code in [401, 403], \
        f"Expected unauthorized access, got {response.status_code}, Response: {response.text}"

    assert response.text is not None
    assert response.text != "", \
        "Expected an error response body, but response body was empty"

    print(f"Create teacher without token validation worked. Response: {response.text}")
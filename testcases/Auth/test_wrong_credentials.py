import requests

from utils.config import BASE_URL


def test_login_with_invalid_credentials():
    payload = {
        "username": "invalid_user",
        "password": "invalid_password"
    }

    response = requests.post(f"{BASE_URL}/login", json=payload)

    assert response.status_code in [400, 401], \
        f"Expected login failure, got {response.status_code}, Response: {response.text}"

    print(f"Invalid login rejected successfully. Response: {response.text}")
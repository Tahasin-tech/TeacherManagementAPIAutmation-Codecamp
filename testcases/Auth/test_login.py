import requests

from utils.config import BASE_URL, USERNAME, PASSWORD


def test_login_with_valid_credentials():
    payload = {
        "username": USERNAME,
        "password": PASSWORD
    }

    response = requests.post(f"{BASE_URL}/login", json=payload)

    assert response.status_code == 200, \
        f"Login failed. Status: {response.status_code}, Response: {response.text}"

    data = response.json()

    assert "authToken" in data, \
        f"authToken not found in response: {data}"
    print("Login successful and authToken received")



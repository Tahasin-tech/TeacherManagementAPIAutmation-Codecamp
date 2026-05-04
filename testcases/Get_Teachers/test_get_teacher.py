from utils.config import BASE_URL
from utils.helper import get_all_teachers


def test_get_all_teachers(headers):
    response = get_all_teachers(BASE_URL, headers)

    assert response.status_code == 200, \
        f"Get all teachers failed. Status code: {response.status_code}, Response: {response.text}"

    data = response.json()

    assert isinstance(data, list), \
        f"Response validation failed. Expected list, got {type(data)}"

    print(f"Response body validation passed: Found all teachers list successfully. Total teachers found: {len(data)}")







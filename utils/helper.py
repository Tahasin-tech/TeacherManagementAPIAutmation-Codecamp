import requests


def create_teacher(base_url, payload, headers):
    response = requests.post(
        f"{base_url}/api/teacher",
        json=payload,
        headers=headers
    )
    return response


def get_all_teachers(base_url, headers):
    response = requests.get(
        f"{base_url}/api/teacher",
        headers=headers
    )
    return response


def get_teacher_by_id(base_url, teacherId, headers):
    response = requests.get(
        f"{base_url}/api/teacher/{teacherId}",
        headers=headers
    )
    return response


def update_teacher(base_url, teacherId, payload, headers):
    response = requests.put(
        f"{base_url}/api/teacher/{teacherId}",
        json=payload,
        headers=headers
    )
    return response


def delete_teacher(base_url, teacherId, headers):
    response = requests.delete(
        f"{base_url}/api/teacher/{teacherId}",
        headers=headers
    )
    return response
from uuid import uuid4

import pytest
import requests
import os
import dotenv


BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"
dotenv.load_dotenv()


@pytest.fixture
def token():
    token = os.environ.get('YANDEX_TOKEN')

    if not token:
        pytest.fail("YANDEX_TOKEN не установлен в переменных окружения")

    return token


@pytest.fixture
def headers(token):
    return {'Authorization': f'OAuth {token}'}


@pytest.fixture
def temp_folder():
    return f"test-folder-{uuid4()}"


@pytest.fixture
def create_and_cleanup_folder(headers, temp_folder):
    folder_path = f"disk:/{temp_folder}"
    response = requests.put(BASE_URL, headers=headers, params={'path': folder_path})

    assert response.status_code in [201, 409]

    yield temp_folder

    requests.delete(BASE_URL, headers=headers, params={'path': folder_path, 'permanently': 'true'})


def test_success_create_folder(headers, temp_folder):
    response = requests.put(BASE_URL, headers=headers, params={'path': f'disk:/{temp_folder}'})

    assert response.status_code == 201

    requests.delete(BASE_URL, headers=headers, params={'path': temp_folder, 'permanently': 'true'})


def test_exists_created_folder(headers, create_and_cleanup_folder):
    folder = create_and_cleanup_folder
    response = requests.get(BASE_URL, headers=headers, params={'path' : f'disk:/{folder}'})

    assert response.status_code == 200

    assert response.json().get('name') == folder

    assert response.json().get('type') == 'dir'

    requests.delete(BASE_URL, headers=headers, params={'path': folder, 'permanently': 'true'})


def test_create_existing_folder(headers, create_and_cleanup_folder):
    folder = create_and_cleanup_folder
    response = requests.put(BASE_URL, headers=headers, params={'path': f'disk:/{folder}'})

    assert response.status_code == 409


def test_create_folder_invalid_path(headers):
    response = requests.put(BASE_URL, headers=headers, params={'path': 'disk://///'})

    assert response.status_code == 404


def test_create_folder_incorrect_request(headers):
    response = requests.put(BASE_URL, headers=headers)

    assert response.status_code == 400

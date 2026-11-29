import allure
import pytest
import requests
from data import email1, password0, email2, password3, password1, password2, email_auth, password_auth_email
from api_testing.api_base import ApiBase
from tests.constant import Links


@pytest.fixture(scope='function')
def use_api_base():
    page = ApiBase()
    return page

@pytest.fixture(scope='session', autouse=False)
def get_token__new_user():
    with allure.step('Получить access токен пользователя'):
        url = f'{Links.BASE_URL}auth/jwt/create/'
        response = requests.post(url, json={"email": email1, "password": password0})
        auth = f"JWT {response.json()['access']}"
        return auth

import allure
import pytest
import requests
from data import email1, password0, email2, password3, password1, password2, email_auth, password_auth_email
from api_testing.api_base import ApiBase
from tests.api_tests.api_constant import ApiConstant
from tests.constant import Links


@pytest.fixture(scope='function')
def use_api_base():
    page = ApiBase()
    return page

# Тесты, управляющие жизненным циклом аккаунта email1: A.2 создаёт, A.3 активирует,
# A.7 проверяет повторную регистрацию. В полном прогоне аккаунтом владеют они.
ACCOUNT_LIFECYCLE_TESTS = {'test_post_auth_user', 'test_post_users_activation', 'test_post_create_auth_user'}


@pytest.fixture(scope='session', autouse=True)
def ensure_email1_account(request):
    """Гарантирует наличие аккаунта email1 при выборочных прогонах API-тестов.

    В полном прогоне жизненным циклом аккаунта управляют сами тесты (A.2 создаёт,
    A.3 активирует, A.25/A.28 удаляют) — фикстура не вмешивается. При прогоне
    отдельного теста (например, A.13) аккаунта может не существовать: фикстура
    регистрирует и активирует его, а после прогона удаляет, восстанавливая
    чистое состояние для следующего полного прогона (A.2 ожидает 201).
    """
    collected = {item.name for item in request.session.items}
    if not collected.isdisjoint(ACCOUNT_LIFECYCLE_TESTS):
        yield
        return

    def jwt_login():
        url = f'{Links.BASE_URL}auth/jwt/create/'
        return requests.post(url, json={"email": email1, "password": password0})

    if jwt_login().status_code == 200:
        yield
        return

    # Аккаунта нет: регистрируем и активируем его (аналогично A.2 + A.3)
    created = False
    create = requests.post(f'{Links.BASE_URL}registration/create/', json=ApiConstant.CREATE_USER)
    if create.status_code == 201:
        try:
            tokens = ApiBase().get_tokens_on_email(email1, password1, 'activate/')
            activate = requests.post(f'{Links.BASE_URL}registration/activate/', json=tokens)
            created = activate.status_code == 200
        except Exception:
            pass
    yield

    # Очистка: удаляем аккаунт, созданный фикстурой, чтобы не мешать следующему полному прогону
    if created:
        login = jwt_login()
        if login.status_code == 200:
            requests.delete(f'{Links.BASE_URL}accounts/me/',
                            headers={'accept': 'application/json',
                                     'Authorization': f"JWT {login.json()['access']}"},
                            json={"current_password": password0})

@pytest.fixture(scope='session', autouse=False)
def get_token__new_user():
    with allure.step('Получить access токен пользователя'):
        url = f'{Links.BASE_URL}auth/jwt/create/'
        response = requests.post(url, json={"email": email1, "password": password0})
        auth = f"JWT {response.json()['access']}"
        return auth

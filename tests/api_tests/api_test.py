from tests.constant import TestData
import pytest
import requests
import allure
from faker import Faker
from data import email1, password0, email2, password3, password1, password2, email_auth, password_auth_email
from api_testing.api_base import ApiBase
from api_testing.assertions import Assertions
from tests.api_tests.api_constant import ApiConstant, StatusCode
from tests.constant import Links, Messages

faker = Faker('En')
Faker.seed()


@allure.epic("Тестирование API")
@pytest.mark.smoke
class TestAPI(ApiBase):
    link = Links
    constant = ApiConstant
    code = StatusCode
    test_data = TestData
    msg = Messages

    @pytest.mark.skip
    @allure.title("A.1 GET Проверка доступности API")
    def test_get_api_healthcheck(self):
        url = f'{self.link.BASE_URL}live/check/'
        response = requests.get(url)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.2 POST Создать пользователя с корректными данными")
    def test_post_auth_user(self):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json=self.constant.CREATE_USER)
        Assertions.assert_status_code(response, self.code.STATUS_201)

    @allure.title("A.3 POST Активация пользователя с корректными данными")
    def test_post_users_activation(self):
        url = f'{self.link.BASE_URL}registration/activate/'
        user_token = self.get_tokens_on_email(email1, password1, 'activate/')
        response = requests.post(url, json=user_token)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.4 POST Пригласить пользователя по email")
    def test_post_api_workspace_id_invite_user(self):
        """Пользователи добавляются по одному. Если пользователя не существует, он будет создан"""
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/invite_user'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json=self.constant.INVITE_USER)
        Assertions.assert_status_code(response, self.code.STATUS_OK)
        msg = self.read_email(email_auth, password_auth_email)
        assert msg

    @allure.title("A.5 POST Повторная отправка ссылки с приглашением пользователя")
    def test_post_api_workspace_id_resend_invite(self):
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/resend_invite'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json={"user_id": invite_user_id})
        response_error = response.json()['detail']['user_id']
        Assertions.assert_status_code(response, self.code.STATUS_400)
        assert response_error == self.msg.RESEND_MSG

    @allure.title("A.6 POST Удаление приглашенного пользователей из РП")
    def test_post_api_workspace_id_kick_user(self):
        """Удаление как из участников так и из приглашенных"""
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/kick_user'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json={"user_id": invite_user_id} | self.constant.INVITE_USER)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.7 POST Регистрация ранее зарегистрированного пользователя")
    def test_post_create_auth_user(self):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json=self.constant.CREATE_USER)
        Assertions.assert_status_code(response, self.code.STATUS_400)

    @allure.title("A.8 POST Создать токен")
    def test_post_auth_jwt_create(self):
        url = f'{self.link.BASE_URL}auth/jwt/create/'
        response = requests.post(url, json={"email": email1, "password": password0})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.9 GET Получить список всех Рабочих пространств авторизованного пользователя")
    def test_get_api_workspace(self):
        header = {'accept': 'application/json', 'Authorization': self.create_tokens(email1, password0)}
        url = f'{self.link.BASE_URL}workspaces/'
        response = requests.get(url, headers=header)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.10 GET Информация о конкретном рабочем пространстве")
    def test_get_api_workspace_id(self):
        auth, workspace_id = self.get_auth_workspace_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/'
        response = requests.get(url, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.11 PATCH Частично обновить данные РП (на данный момент только имя)")
    def test_patch_api_workspace_id(self):
        auth, workspace_id = self.get_auth_workspace_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/'
        response = requests.patch(url, headers={'accept': 'application/json', 'Authorization': auth},
                                  json=self.constant.WORKSPACE)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.12 POST Подтверждение приглашения в РП")
    def test_post_api_workspace_confirm_invite(self):
        auth, workspace_id = self.get_auth_workspace_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/invite_user'
        requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                      json=self.constant.INVITE_USER)
        auth_2 = self.get_token_on_email(email_auth, password_auth_email, 'invite/workspace/')
        url = f'{self.link.BASE_URL}workspaces/confirm_invite/'
        response = requests.post(url, headers={'accept': 'application/json'},
                                 json={"token": auth_2})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.13 DELETE Удалить РП")
    def test_delete_api_workspace_id(self):
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}workspaces/{workspace_id}/'
        response = requests.delete(url, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.14 POST Создать доску без указания РП")
    def test_post_api_board_create(self):
        """Создание доски без указания РП, будет создано дефолтное РП для этой доски"""
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}boards/lazy_create/'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json=self.constant.BOARD_CREATE)
        Assertions.assert_status_code(response, self.code.STATUS_201)

    @allure.title("A.15 GET Список всех пользователей доски для назначения ответственных")
    def test_get_api_board_users(self):
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}boards/users/?workspace={workspace_id}'
        response = requests.get(url, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.16 POST Создать Рабочее пространство")
    def test_post_api_workspace(self):
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}workspaces/'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json=self.constant.WORKSPACE)
        Assertions.assert_status_code(response, self.code.STATUS_201)

    @allure.title("A.17 GET Получить список всех пользователей для поиска")
    def test_get_api_user_list(self):
        auth, workspace_id, invite_user_id = self.get_auth_workspace_id_and_invite_user_id()
        url = f'{self.link.BASE_URL}workspaces/user_list/?search=tes&workspace_id={workspace_id}'
        response = requests.get(url, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @pytest.mark.skip
    @allure.title("A.18 POST Обновить JWT refresh token авторизованного пользователя")
    def test_post_auth_jwt_refresh(self):
        url = f'{self.link.BASE_URL}auth/jwt/refresh/'
        refresh = self.create_tokens(email1, password0)[1]
        response = requests.post(url, json={"refresh": refresh})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.19 GET GET Получение информации о текущем пользователе")
    def test_get_auth_user_me(self):
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}accounts/me/'
        response = requests.get(url, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.20 POST Запрос на смену почты")
    def test_post_auth_change_email(self):
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}accounts/change_email/'
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json=self.constant.NEW_EMAIL)
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.21 POST Подтверждение смены почты пользователя. Токен из ссылки auth/change_email/{token}.")
    def test_post_auth_change_email_confirm(self):
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}accounts/change_email_confirm/'
        token_email = self.get_token_on_email(email2, password2, 'token=')
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json={"token": token_email, "email": email2, "password": password0})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.22 POST Сброс пароля")
    def test_post_auth_users_reset_password(self):
        url = f'{self.link.BASE_URL}accounts/reset_password/'
        response = requests.post(url, headers={'accept': 'application/json'},
                                 json={"email": email2})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.23 POST Подтверждение сброса пароля. Когда пользователь переходит по ссылке \
    auth/password/reset/confirm/{uid}/{token}")
    def test_post_auth_users_reset_password_confirm(self):
        url = f'{self.link.BASE_URL}accounts/reset_password_confirm/'
        tokens = self.get_tokens_on_email(email2, password2, 'confirm/')
        response = requests.post(url, headers={'accept': 'application/json'},
                                 json=tokens | {"new_password": password3, "re_new_password": password3})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.24 POST Установить новый пароль. Используется в личном кабинете после авторизации.")
    def test_post_auth_users_set_password(self):
        auth = self.create_tokens(email2, password3)
        url = f'{self.link.BASE_URL}accounts/set_password/'
        test_data1 = {
            "new_password": password3.lower(),
            "re_new_password": password3.lower(),
            "current_password": password3
        }
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth},
                                 json=test_data1)
        print(response.text)
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

        url_auth = f'{self.link.BASE_URL}accounts/me/'
        response1 = requests.get(url_auth, headers={'accept': 'application/json', 'Authorization': auth})
        Assertions.assert_status_code(response1, self.code.STATUS_OK)

        auth_2 = self.create_tokens(email2, password3.lower())
        test_data2 = {
            "new_password": password3,
            "re_new_password": password3,
            "current_password": password3.lower()
        }
        response = requests.post(url, headers={'accept': 'application/json', 'Authorization': auth_2},
                                 json=test_data2)
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

        response2 = requests.get(url_auth, headers={'accept': 'application/json', 'Authorization': auth_2})
        Assertions.assert_status_code(response2, self.code.STATUS_OK)

        Assertions.assert_equal(response1.json(), response2.json())

    @allure.title("A.25 DELETE Удалить авторизованного пользователя")
    def test_delete_auth_users_me(self):
        auth = self.create_tokens(email2, password3)
        url = f'{self.link.BASE_URL}accounts/me/'
        response = requests.delete(url, headers={'accept': 'application/json', 'Authorization': auth},
                                   json={"current_password": password3})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @allure.title("A.26 POST Регистрация пользователя без электронной почты")
    def test_post_create_user_no_email(self):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json=self.constant.CREATE_USER_NO_EMAIL)
        with allure.step(f"Expected message: {self.constant.NO_DATA}"):
            assert response.json()["email"] == self.constant.NO_DATA, \
                f'Expected message: {self.constant.NO_DATA}, actual message: {response.json()["email"]}'
        Assertions.assert_status_code(response, self.code.STATUS_400)

    @allure.title("A.27 POST Регистрация пользователя без пароля")
    def test_post_create_user_no_password(self):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json=self.constant.CREATE_USER_NO_PASSWORD)
        with allure.step(f"Expected message: {self.constant.NO_DATA}"):
            assert response.json()["password"] == self.constant.NO_DATA, \
                f'Expected message: {self.constant.NO_DATA}, actual message: {response.json()["password"]}'
        Assertions.assert_status_code(response, self.code.STATUS_400)

    @allure.title("A.28 POST Регистрация пользователя без подтверждения подписки")
    def test_post_create_user_no_subscriber(self):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json=self.constant.CREATE_USER_NO_SUBSCRIBER)
        Assertions.assert_status_code(response, self.code.STATUS_201)
        url = f'{self.link.BASE_URL}registration/activate/'
        user_token = self.get_tokens_on_email(email1, password1, 'activate/')
        response = requests.post(url, json=user_token)
        Assertions.assert_status_code(response, self.code.STATUS_OK)

    @allure.title("A.29 DELETE Удалить авторизованного пользователя")
    def test_delete_auth_users_me_new(self):
        auth = self.create_tokens(email1, password0)
        url = f'{self.link.BASE_URL}accounts/me/'
        response = requests.delete(url, headers={'accept': 'application/json', 'Authorization': auth},
                                   json={"current_password": password0})
        Assertions.assert_status_code(response, self.code.STATUS_CREATE)

    @pytest.mark.parametrize('password', test_data.WEAK_PASSWORD)
    @allure.title("A.30 POST Создать пользователя с некорректными данными")
    def test_post_auth_user_weak_password(self, password):
        url = f'{self.link.BASE_URL}registration/create/'
        response = requests.post(url, json={
            "subscriber": "true",
            "email": email1,
            "password": password,
            "re_password": password
        })
        Assertions.assert_status_code(response, self.code.STATUS_400)

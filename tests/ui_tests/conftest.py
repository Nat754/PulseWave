import allure
import pytest
import requests
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from api_testing.api_base import ApiBase
from data import email1, email_auth, password0
from pages.board_page import BoardPage
from pages.footer import FooterPage
from pages.header import HeaderPage
from pages.lending_page import LendingPage
from pages.login_page import LoginPage
from pages.password_recovery_page import PasswordRecoveryPage
from pages.signup_page import SignUpPage
from pages.workspace_page import WorkspacePage
from tests.constant import Links

# Кнопка 'OK' в диалоге cookie нового фронта (app.pulsewave.ru)
COOKIES_OK_BUTTON = (By.CSS_SELECTOR, '[data-slot="alert-dialog-footer"] button')
COOKIES_DIALOG = (By.CSS_SELECTOR, '[data-slot="alert-dialog-content"]')


@pytest.fixture()
def auth_user(driver):
    page_auth_user = LoginPage(driver)
    driver.get(Links.LOGIN_PAGE)
    # Новый фронт: диалог cookie закрывается с анимацией — дождаться скрытия, иначе поля некликабельны
    accept_all_cookies(driver)
    page_auth_user.input_email(email_auth)
    page_auth_user.input_password(password0)
    page_auth_user.click_submit()
    page_auth_user.check_changed_url_login()
    page = WorkspacePage(driver)
    page.loader_is_not_visible()
    return page


@allure.step('Согласиться с использованием файлов cookies, если высветилось окно')
def accept_all_cookies(driver):
    # Новый фронт: диалог cookie с кнопкой 'OK'
    try:
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(COOKIES_OK_BUTTON)).click()
        # Дождаться закрытия диалога: пока он анимируется, оверлей перекрывает поля формы
        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(COOKIES_DIALOG))
        return
    except TimeoutException:
        pass
    # Старый фронт: кнопка 'Принимаю все'
    page = FooterPage(driver)
    try:
        page.get_allow_all_cookies().click()
    except TimeoutException:
        pass


@pytest.fixture()
@allure.step("Открыть доску со страницы рабочих пространств")
def board_open(auth_user, driver):
    page = BoardPage(driver)
    page.open_first_board()
    return page


@pytest.fixture()
def footer_open(driver, url):
    with allure.step(f"Открыть страницу '{url}'"):
        page = FooterPage(driver)
        driver.get(url)
        accept_all_cookies(driver)
    return page


@pytest.fixture()
def header_open(driver, url):
    with allure.step(f"Открыть страницу '{url}'"):
        page = HeaderPage(driver)
        driver.get(url)
        accept_all_cookies(driver)
    return page


@pytest.fixture()
@allure.step("Открыть страницу Регистрации")
def signup_page_open(driver):
    page = SignUpPage(driver)
    driver.get(Links.SIGNUP_PAGE)
    accept_all_cookies(driver)
    return page


@pytest.fixture()
def signup_user_cleanup():
    """Гарантирует удаление зарегистрированного пользователя после теста, даже если
    тест упал до шага удаления через UI. Иначе недозавершённая очистка оставляет
    аккаунт, и следующий прогон регистрации падает на уже зарегистрированном email."""
    yield
    try:
        auth = ApiBase.create_tokens(email1, password0)
        requests.delete(f'{Links.BASE_URL}accounts/me/',
                        headers={'accept': 'application/json', 'Authorization': auth},
                        json={"current_password": password0})
    except Exception:
        pass


@pytest.fixture()
def workspace_cleanup():
    """Гарантирует удаление тестовых рабочих пространств через API после теста, даже
    если тест упал до шага удаления через UI. Фикстура отдаёт список имён: тест
    добавляет в него созданные пространства, а очистка удаляет их по имени."""
    names = []
    yield names
    try:
        auth = ApiBase.create_tokens(email_auth, password0)
        headers = {'accept': 'application/json', 'Authorization': auth}
        response = requests.get(f'{Links.BASE_URL}workspaces/', headers=headers)
        for workspace in response.json():
            if workspace['name'] in names:
                requests.delete(f"{Links.BASE_URL}workspaces/{workspace['id']}/", headers=headers)
    except Exception:
        pass


@pytest.fixture()
@allure.step("Открыть страницу входа")
def login_page_open(driver):
    page = LoginPage(driver)
    driver.get(Links.LOGIN_PAGE)
    accept_all_cookies(driver)
    return page


@pytest.fixture()
@allure.step("Открыть главную страницу")
def main_page_open(driver):
    page = LendingPage(driver)
    driver.get(Links.START_PAGE)
    return page


@pytest.fixture()
@allure.step("Открыть страницу восстановления пароля")
def recovery_page_open(driver):
    page = PasswordRecoveryPage(driver)
    driver.get(Links.PASSWORD_RECOVERY)
    accept_all_cookies(driver)
    return page


@pytest.fixture()
def lending_open(driver, url):
    with allure.step(f"Открыть страницу '{url}'"):
        page = LendingPage(driver)
        driver.get(url)
    return page

import allure
import pytest

from api_testing.api_base import ApiBase
from data import email_auth, password0, emailx, password_auth_email
from pages.login_page import LoginPage
from tests.constant import Links, LoginConstant, Messages, PasswordRecoveryConstant


@pytest.mark.smoke
@allure.epic(f"Тестирование страницы '{PasswordRecoveryConstant.RECOVERY_PAGE_TITLE}'")
class TestPasswordRecoveryPage:
    const = Links
    login = LoginConstant
    recovery = PasswordRecoveryConstant
    message = Messages

    @allure.title(f"R.1 Проверка текста заголовка '{recovery.RECOVERY_PAGE_TITLE}'")
    @pytest.mark.regress
    def test_get_title_recovery(self, recovery_page_open):
        title = recovery_page_open.get_title_recovery().text
        assert title == self.recovery.RECOVERY_PAGE_TITLE, f'Неверный заголовок "{title}"'

    @pytest.mark.regress
    def test_get_css_property_recovery_title(self, recovery_page_open):
        allure.dynamic.title(f"R.2 Проверка CSS-свойств заголовка '{self.recovery.RECOVERY_PAGE_TITLE}'")
        element = recovery_page_open.get_title_recovery()
        for css_property, figma, name in self.recovery.CHECK_TITLE:
            with allure.step(
                    f"Проверить соответствие {name} заголовка '{self.recovery.RECOVERY_PAGE_TITLE}' макету"):
                mean_css = element.value_of_css_property(css_property)
                assert mean_css == figma, \
                    f"Не прошла проверка соответствия {name} заголовка '{self.recovery.RECOVERY_PAGE_TITLE}' \
                    макету: '{mean_css}' != '{figma}'"

    @allure.title(f"R.3 Проверка неактивности кнопки '{recovery.RESUME_BUTTON_TEXT}' без заполнения поля емайл")
    def test_check_resume_button_is_not_clickable_without_email(self, recovery_page_open):
        assert recovery_page_open.check_resume_button_is_not_clickable(), \
            f"Кликабельна кнопка '{self.recovery.RESUME_BUTTON_TEXT}' без заполнения поля емайл"

    @allure.title("R.4 Проверить сообщение об отправке ссылки восстановления пароля на емайл")
    @pytest.mark.regress
    def test_fill_correct_email(self, recovery_page_open):
        with allure.step('Заполнить поле емайл'):
            recovery_page_open.fill_email_to_recovery_password(email_auth)
        with allure.step(f"Нажать кнопку '{self.recovery.RESUME_BUTTON_TEXT}'"):
            recovery_page_open.click_resume_button()
        recovery_page_open.wait_changed_url(self.const.PASSWORD_RECOVERY)
        with allure.step(f"Проверить заголовок состояния 'письмо отправлено' '{self.recovery.SENT_PAGE_TITLE}'"):
            assert recovery_page_open.get_title_recovery().text == self.recovery.SENT_PAGE_TITLE, \
                'Не произошел переход на состояние "письмо отправлено"'
        text = recovery_page_open.get_message_text()
        ApiBase.read_email(email_auth, password_auth_email)
        assert text == f'{self.message.EMAIL_WAS_SEND} {email_auth} {self.message.GO_TO_EMAIL}', \
            f"ОР: {self.message.EMAIL_WAS_SEND} {email_auth} {self.message.GO_TO_EMAIL}, ФР: {text}"

    @allure.title("R.5 Восстановить пароль на корректный емайл")
    def test_recovery_password_to_fill_correct_email(self, recovery_page_open, driver):
        with allure.step('Заполнить поле емайл'):
            recovery_page_open.fill_email_to_recovery_password(email_auth)
        with allure.step(f"Нажать кнопку '{self.recovery.RESUME_BUTTON_TEXT}'"):
            recovery_page_open.click_resume_button()
        with allure.step('Получить ссылку восстановления пароля из письма'):
            link = recovery_page_open.get_link_recovery_password_by_email()
        driver.get(link)
        with allure.step(f"Проверить заголовок страницы нового пароля '{self.recovery.CONFIRM_PAGE_TITLE}'"):
            assert recovery_page_open.get_title_recovery().text == self.recovery.CONFIRM_PAGE_TITLE, \
                'Не открылась страница установки нового пароля'
        with allure.step('Ввести пароль в поле пароль'):
            recovery_page_open.fill_password_recovery(password0)
        with allure.step('Ввести пароль в поле подтверждение пароля'):
            recovery_page_open.fill_confirm_password_recovery(password0)
        with allure.step(f"Нажать кнопку '{self.recovery.SAVE_PASSWORD_BUTTON_TEXT}'"):
            recovery_page_open.click_save_password_button()
        recovery_page_open.wait_changed_url(link)
        login_page = LoginPage(driver)
        with allure.step('Заполнить поле емайл'):
            login_page.input_email(email_auth)
        with allure.step('Проверить переход на страницу авторизации'):
            assert login_page.get_title_login().text == self.login.LOGIN_PAGE_TITLE, \
                'Не произошел переход на страницу авторизации после сохранения пароля'
        with allure.step('Ввести пароль в поле пароль'):
            login_page.input_password(password0)
        with allure.step(f"Нажать кнопку '{self.login.TEXT_LOGIN}'"):
            login_page.click_submit()
        login_page.check_changed_url_login()
        with allure.step('Проверка успешного перехода в приложение'):
            assert driver.current_url == self.const.MAIN_PAGE, \
                f'ОР: {self.const.MAIN_PAGE}, ФР: {driver.current_url}'

    @allure.title("R.6 Восстановить пароль на некорректный емайл")
    def test_recovery_password_to_fill_incorrect_email(self, recovery_page_open):
        with allure.step('Заполнить поле емайл'):
            recovery_page_open.fill_email_to_recovery_password(emailx)
        with allure.step(f"Нажать кнопку '{self.recovery.RESUME_BUTTON_TEXT}'"):
            recovery_page_open.click_resume_button()
        text = recovery_page_open.get_invalid_email_message()
        assert text == f'{self.message.NON_EXISTENT_EMAIL}', f"ОР: {self.message.NON_EXISTENT_EMAIL}, ФР: {text}"

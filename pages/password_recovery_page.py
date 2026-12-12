from data import email_auth, password_auth_email
from locators.password_recovery_locators import PasswordRecoveryLocators
from pages.base_page import BasePage
import allure
from tests.constant import PasswordRecoveryConstant
from tests.constant import Messages, Links
from api_testing.api_base import ApiBase


class PasswordRecoveryPage(BasePage):
    recovery = PasswordRecoveryConstant()
    locator = PasswordRecoveryLocators()
    message = Messages()
    const = Links()

    def is_app_page(self):
        """Новый фронт (приложение app.pulsewave.ru): карточки shadcn с отдельными
        формами запроса ссылки, состояния 'письмо отправлено' и нового пароля"""
        return 'app.' in self.driver.current_url

    @staticmethod
    @allure.step('Получить ссылку для смены пароля на email')
    def get_link_recovery_password_by_email():
        msg = ApiBase.read_email(email_auth, password_auth_email)
        first = msg.find(Links.MAIN_PAGE)
        end = msg[first:].find('"')
        link = msg[first:first + end]
        return link

    @allure.step(f"Проверка видимости заголовка {recovery.RECOVERY_PAGE_TITLE}")
    def get_title_recovery(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.RECOVERY_TITLE_APP)
        return self.element_is_visible(self.locator.RECOVERY_TITLE)

    @allure.step("Проверка видимости кнопки 'Принимаю все' в сообщении о принятии файлов cookie")
    def get_allow_all_cookies(self):
        return self.element_is_visible(self.locator.ALLOW_ALL_COOKIES)

    @allure.step(f"Проверка неактивности кнопки '{recovery.RESUME_BUTTON_TEXT}'")
    def check_resume_button_is_not_clickable(self):
        if self.is_app_page():
            return self.element_is_present(self.locator.SUBMIT_BUTTON_APP).get_attribute('disabled') is not None
        return self.element_is_not_clickable(self.locator.SUBMIT_BUTTON)

    def fill_email_to_recovery_password(self, email):
        field = self.element_is_visible(self.locator.INPUT_EMAIL_APP if self.is_app_page()
                                        else self.locator.INPUT_EMAIL)
        field.clear()
        return field.send_keys(email)

    @allure.step(f"Нажать кнопку '{recovery.RESUME_BUTTON_TEXT}'")
    def click_resume_button(self):
        locator = self.locator.SUBMIT_BUTTON_APP if self.is_app_page() else self.locator.SUBMIT_BUTTON
        return self.element_is_clickable(locator).click()

    @allure.step(f"Нажать кнопку '{recovery.SAVE_PASSWORD_BUTTON_TEXT}' на странице нового пароля")
    def click_save_password_button(self):
        locator = self.locator.SUBMIT_CONFIRM_APP if self.is_app_page() else self.locator.SUBMIT_BUTTON
        return self.element_is_clickable(locator).click()

    @allure.step("Получить текст сообщения")
    def get_message_text(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.MESSAGE_SENT_APP).text
        return self.element_is_visible(self.locator.MESSAGE_SENT_EMAIL).text

    def fill_password_recovery(self, password):
        field = self.element_is_visible(self.locator.INPUT_PASSWORD_APP if self.is_app_page()
                                        else self.locator.INPUT_PASSWORD)
        field.clear()
        return field.send_keys(password)

    def fill_confirm_password_recovery(self, password):
        field = self.element_is_visible(self.locator.INPUT_CONFIRM_PASSWORD_APP if self.is_app_page()
                                        else self.locator.INPUT_CONFIRM_PASSWORD)
        field.clear()
        return field.send_keys(password)

    @allure.step('Ждать обновление страницы')
    def check_changed_url_login(self):
        return self.wait_changed_url(self.const.LOGIN_PAGE)

    @allure.step("Получить текст сообщения о неверном емайл")
    def get_invalid_email_message(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.FIELD_ERROR_APP).text
        return self.element_is_visible(self.locator.INVALID_EMAIL).text

from locators.login_locators import LoginPageLocators
from pages.base_page import BasePage
import allure
from tests.constant import LoginConstant
from tests.constant import Messages, Links


class LoginPage(BasePage):
    login = LoginConstant()
    locator = LoginPageLocators()
    message = Messages()
    link = Links()

    @allure.step(f"Проверка видимости заголовка {login.TEXT_LOGIN}")
    def get_title_login(self):
        return self.element_is_visible(self.locator.TITLE_LOGIN)

    @allure.step("Проверка видимости кнопки 'OK' в сообщении о принятии файлов cookie")
    def get_allow_all_cookies(self):
        return self.element_is_visible(self.locator.ALLOW_ALL_COOKIES)

    def input_email(self, email):
        field = self.element_is_visible(self.locator.EMAIL)
        field.clear()
        return field.send_keys(email)

    def input_password(self, password):
        field = self.element_is_visible(self.locator.PASSWORD)
        field.clear()
        return field.send_keys(password)

    @allure.step(f"Нажать кнопку '{login.TEXT_LOGIN}'")
    def click_submit(self):
        return self.element_is_clickable(self.locator.SUBMIT).click()

    @allure.step(f"Проверка неактивности кнопки '{login.TEXT_LOGIN}'")
    def button_login_not_active(self):
        return self.element_is_present(self.locator.SUBMIT).get_attribute('disabled') is not None

    @allure.step(f"Высветилась ошибка: '{message.WRONG_PASSWORD_MSG}'")
    def check_wrong_password_message(self):
        return self.element_is_visible(self.locator.ERROR_TOAST)

    @allure.step(f"Видимость подсказки: '{message.FORGOT_PASSWORD_MSG}'")
    def check_forgot_password_message(self):
        return self.element_is_visible(self.locator.FORGOT_PASSWORD)

    @allure.step("Нажать иконку показа/скрытия пароля")
    def click_password_toggle(self):
        return self.element_is_clickable(self.locator.PASSWORD_TOGGLE).click()

    @allure.step("Получить поле пароль")
    def get_password_field(self):
        return self.element_is_present(self.locator.PASSWORD)

    @allure.step("Получить подсказку иконки показа/скрытия пароля")
    def get_password_toggle_label(self):
        return self.element_is_present(self.locator.PASSWORD_TOGGLE).get_attribute('aria-label')

    @allure.step('Ждать обновление страницы')
    def check_changed_url_login(self):
        return self.wait_changed_url(self.link.LOGIN_PAGE)

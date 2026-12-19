from selenium.webdriver import Keys
from selenium.webdriver.support.ui import WebDriverWait as Wait
import allure
from api_testing.api_base import ApiBase
from locators.signup_locators import SignUpLocators
from pages.general_page import GeneralPage
from tests.constant import SignUpConstants, Messages, Links


class SignUpPage(GeneralPage):
    signup = SignUpConstants()
    locator = SignUpLocators()
    message = Messages()
    const = Links()

    @staticmethod
    def get_confirm_signup_to_email(my_email, my_password):
        msg = ApiBase.read_email(my_email, my_password)
        first = msg.find(Links.MAIN_PAGE)
        end = msg[first:].find('"')
        link = msg[first:first + end]
        return link

    @allure.step(f"Проверка видимости заголовка {signup.TEXT_SIGNUP}")
    def get_title_signup(self):
        return self.element_is_visible(self.locator.TITLE_SIGNUP)

    @allure.step("Проверка видимости кнопки 'OK' в сообщении о принятии файлов cookie")
    def get_allow_all_cookies(self):
        return self.element_is_visible(self.locator.ALLOW_ALL_COOKIES)

    @allure.step(f"Видимость сообщения: '{message.PULSEWAVE_TERMS_MSG}'")
    def check_pulsewave_terms_message(self):
        return self.element_is_visible(self.locator.TERMS_MESSAGE)

    @allure.step(f"Видимость сообщения: '{message.PULSEWAVE_POLICY_MSG}'")
    def check_pulsewave_policy_message(self):
        return self.element_is_visible(self.locator.POLICY_MESSAGE)

    @allure.step("Согласиться с условиями использования")
    def check_box_terms(self):
        checkbox = self.element_is_visible(self.locator.CHECKBOX_TERMS)
        if checkbox.get_attribute('aria-checked') != 'true':
            checkbox.click()

    @allure.step("Согласиться на получение новостей и обновлений PulseWave")
    def check_box_marketing(self):
        checkbox = self.element_is_visible(self.locator.CHECKBOX_MARKETING)
        if checkbox.get_attribute('aria-checked') != 'true':
            checkbox.click()

    @allure.step('Проверка перехода по ссылке "Пользовательское соглашение"')
    def check_agreement_message_terms_of_service(self):
        self.element_is_clickable(self.locator.TERMS_OF_SERVICE_LINK).click()
        self.check_number_of_windows_to_be_equal(2)
        self.switch_to_new_window()
        url = self.driver.current_url
        return url

    @allure.step('Проверка перехода по ссылке "Политика конфиденциальности"')
    def check_agreement_message_policy_service(self):
        self.element_is_clickable(self.locator.POLICY_SERVICE_LINK).click()
        self.check_number_of_windows_to_be_equal(2)
        self.switch_to_new_window()
        url = self.driver.current_url
        return url

    def put_data_to_email_field(self, data_email):
        """Put data to email field"""
        field = self.element_is_visible(self.locator.EMAIL_FIELD)
        field.clear()
        return field.send_keys(data_email)

    def put_data_to_password_field(self, data_password):
        """Put data to password field"""
        field = self.element_is_visible(self.locator.PASSWORD_FIELD)
        field.clear()
        return field.send_keys(data_password)

    def put_data_to_confirm_password_field(self, data_confirm_password):
        """Put data to confirm password field"""
        field = self.element_is_visible(self.locator.CONFIRM_PASSWORD_FIELD)
        field.clear()
        return field.send_keys(data_confirm_password)

    @allure.step(f"Проверка неактивности кнопки '{signup.TEXT_SIGNUP}'")
    def button_registration_not_active(self):
        return self.element_is_present(self.locator.SUBMIT_BUTTON).get_attribute('disabled') is not None

    @allure.step("Нажать кнопку 'Зарегистрироваться'")
    def click_button_submit(self):
        return self.element_is_clickable(self.locator.SUBMIT_BUTTON).click()

    @allure.step("Получить сообщение об ошибке под полем формы")
    def get_error_message(self):
        return self.element_is_visible(self.locator.FIELD_ERROR)

    @allure.step("Получить сообщение состояния 'Подтверждение регистрации'")
    def get_pending_message(self):
        return self.element_is_visible(self.locator.PENDING_MESSAGE).text

    @allure.step("Получить сообщение 'Поздравляем!' на странице активированного аккаунта")
    def get_success_message(self):
        return self.element_is_visible(self.locator.SUCCESS_MESSAGE)

    @allure.step("Дождаться перехода на страницу 'Аккаунт активирован'")
    def wait_account_activated(self):
        # Ссылка из письма открывает промежуточную страницу "Активация аккаунта",
        # которая автоматически перенаправляет на страницу успешной активации
        Wait(self.driver, self.timeout).until(lambda d: '/auth/activate/success' in d.current_url)
        return self.driver.current_url

    @allure.step("Нажать иконку меню учётной записи")
    def click_button_avatar(self):
        return self.element_is_clickable(self.locator.AVATAR).click()

    @allure.step("Нажать Настройки")
    def click_settings(self):
        return self.element_is_clickable(self.locator.ACCOUNT_MENU).click()

    @allure.step("Перейти в настройки")
    def click_button_settings(self):
        return self.element_is_clickable(self.locator.ACCOUNT_MENU).click()

    @allure.step("Перейти на вкладку 'Безопасность'")
    def click_security_tab(self):
        return self.element_is_clickable(self.locator.SECURITY_TAB).click()

    @allure.step("Нажать ссылку 'Удалить профиль'")
    def click_delete_profile(self):
        return self.element_is_clickable(self.locator.DELETE_PROFILE_BUTTON).click()

    @allure.step("ОК")
    def click_ok_button(self):
        return self.element_is_clickable(self.locator.WELCOME_BUTTON).click()

    @allure.step("Ввести текущий пароль для подтверждения удаления профиля")
    def confirm_delete_profile(self, password):
        field = self.element_is_visible(self.locator.DELETE_PROFILE_INPUT)
        field.send_keys(password)
        field.send_keys(Keys.ENTER)
        return self.get_toast_message()

    @allure.step("Получить сообщение-уведомление (toast)")
    def get_toast_message(self):
        return self.element_is_visible(self.locator.TOAST).text

    @allure.step("Нажать ссылку 'Выйти'")
    def click_exit_button(self):
        return self.element_is_clickable(self.locator.LOGOUT_MENU_ITEM).click()

    @allure.step("Получить сообщение подтверждения выхода")
    def get_message_to_exit(self):
        return self.element_is_visible(self.locator.LOGOUT_DIALOG_MESSAGE).text

import allure
import pytest
from data import email_auth, email2, password0
from tests.constant import Links, Messages, LoginConstant


@pytest.mark.smoke
@allure.epic(f"Тестирование страницы '{LoginConstant.TEXT_LOGIN}'")
class TestLoginPage:
    const = Links()
    login = LoginConstant()
    message = Messages()

    @pytest.mark.regress
    @allure.title(f"L.1 Проверка текста заголовка '{login.TEXT_LOGIN}'")
    def test_get_title_login(self, login_page_open):
        title = login_page_open.get_title_login().text
        assert title == self.login.LOGIN_PAGE_TITLE, f'Неверный заголовок "{title}"'

    @pytest.mark.parametrize('css_property, figma, name', login.CHECK_TITLE)
    @pytest.mark.regress
    def test_get_css_property(self, login_page_open, css_property, figma, name):
        allure.dynamic.title(f"L.2 Проверка {name} заголовка '{self.login.TEXT_LOGIN}'")
        element = login_page_open.get_title_login()
        mean_css = element.value_of_css_property(css_property)
        assert mean_css == figma, f"Не прошла проверка соответствия {name} заголовка '{self.login.TEXT_LOGIN}' макету"

    @allure.title(f"L.3 Проверка редиректа на страницу восстановления пароля при клике на ссылку "
                  f"\'{message.FORGOT_PASSWORD_MSG}'")
    def test_redirect_password_recovery(self, login_page_open, driver):
        link = driver.current_url
        login_page_open.check_forgot_password_message().click()
        login_page_open.wait_changed_url(link)
        assert driver.current_url == self.const.PASSWORD_RECOVERY, \
            'Не произошел переход на страницу восстановления пароля'

    @allure.title("L.4 Авторизация с корректными данными")
    def test_login(self, login_page_open, driver):
        with allure.step('Ввести в поле емайл корректные данные'):
            login_page_open.input_email(email_auth)
        with allure.step('Ввести в поле пароль корректные данные'):
            login_page_open.input_password(password0)
        login_page_open.click_submit()
        login_page_open.check_changed_url_login()
        assert driver.current_url == self.const.MAIN_PAGE, 'Не прошла авторизация с корректными данными'

    @allure.title("L.5 Авторизация с некорректным паролем")
    def test_login_wrong_password(self, login_page_open):
        with allure.step('Ввести в поле емайл корректные данные'):
            login_page_open.input_email(email_auth)
        with allure.step('Ввести в поле пароль некорректные данные'):
            login_page_open.input_password('password')
        login_page_open.click_submit()
        element = login_page_open.check_wrong_password_message()
        with allure.step(f'Проверить текст сообщения: "{self.message.WRONG_PASSWORD_MSG}"'):
            assert element.text == self.message.WRONG_PASSWORD_MSG, f'Нет сообщения: "{self.message.WRONG_PASSWORD_MSG}"'
        with allure.step(f'Проверить цвет сообщения: "{self.message.WRONG_PASSWORD_MSG}"'):
            assert element.value_of_css_property('color') == self.login.WRONG_PASSWORD_CSS['color'], \
                f'Цвет сообщения {self.message.WRONG_PASSWORD_MSG} не соответствует макету'
        with allure.step(f'Проверить размер шрифта сообщения: "{self.message.WRONG_PASSWORD_MSG}"'):
            assert element.value_of_css_property('font-size') == self.login.WRONG_PASSWORD_CSS['font-size'], \
                'Размер шрифта сообщения о неверном пароле не соответствует макету'
        with allure.step(f'Проверить насыщенность шрифта сообщения: "{self.message.WRONG_PASSWORD_MSG}"'):
            assert element.value_of_css_property('font-weight') == self.login.WRONG_PASSWORD_CSS['font-weight'], \
                'Насыщенность шрифта сообщения о неверном пароле не соответствует макету'

    @allure.title(f"L.6 Окно авторизации сообщение '{message.FORGOT_PASSWORD_MSG}'")
    def test_login_message_forgot_password(self, login_page_open):
        element = login_page_open.check_forgot_password_message()
        with allure.step(f'Проверить текст сообщения: "{self.message.FORGOT_PASSWORD_MSG}"'):
            assert element.text == self.message.FORGOT_PASSWORD_MSG, \
                f'Нет сообщения: "{self.message.FORGOT_PASSWORD_MSG}"'
        with allure.step(f'Проверить цвет шрифта сообщения: "{self.message.FORGOT_PASSWORD_MSG}"'):
            assert element.value_of_css_property('color') == self.login.FORGOT_PASSWORD_CSS['color'], \
                'Цвет шрифта сообщения не соответствует макету'
        with allure.step(f'Проверить размер шрифта сообщения: "{self.message.FORGOT_PASSWORD_MSG}"'):
            assert element.value_of_css_property('font-size') == self.login.FORGOT_PASSWORD_CSS['font-size'], \
                'Размер шрифта сообщения не соответствует макету'
        with allure.step(f'Проверить насыщенность шрифта сообщения: "{self.message.FORGOT_PASSWORD_MSG}"'):
            assert element.value_of_css_property('font-weight') == self.login.FORGOT_PASSWORD_CSS['font-weight'], \
                'Насыщенность шрифта сообщения не соответствует макету'

    @allure.title("L.7 Авторизация с некорректным емайл")
    def test_login_not_auth_email(self, login_page_open):
        with allure.step('Ввести в поле емайл некорректные данные'):
            login_page_open.input_email('test' + email2)
        with allure.step('Ввести в поле пароль корректные данные'):
            login_page_open.input_password(password0)
        login_page_open.click_submit()
        element = login_page_open.check_wrong_password_message()
        with allure.step(f'Проверить текст сообщения: "{self.message.WRONG_PASSWORD_MSG}"'):
            assert element.text == self.message.WRONG_PASSWORD_MSG, f'Нет сообщения: "{self.message.WRONG_PASSWORD_MSG}"'

    @allure.title("L.8 Авторизация с пустым емайл")
    def test_login_without_email(self, login_page_open):
        with allure.step('Оставить поле e-mail пустым'):
            login_page_open.input_email('')
        with allure.step('Ввести в поле пароль корректные данные'):
            login_page_open.input_password(password0)
        assert login_page_open.button_login_not_active(), 'Нет проверки на заполнение обязательного поля емайл'

    @allure.title("L.9 Авторизация с пустым паролем")
    def test_login_without_password(self, login_page_open):
        with allure.step('Ввести в поле емайл корректные данные'):
            login_page_open.input_email(email_auth)
        with allure.step('Оставить поле пароль пустым'):
            login_page_open.input_password('')
        assert login_page_open.button_login_not_active(), 'Нет проверки на заполнение обязательного поля пароль'

    @allure.title("L.10 Авторизация с логином заглавными буквами")
    def test_login_caps(self, login_page_open, driver):
        with allure.step('Ввести в поле емайл корректные данные заглавными'):
            login_page_open.input_email(email_auth.upper())
        with allure.step('Ввести в поле пароль корректные данные'):
            login_page_open.input_password(password0)
        login_page_open.click_submit()
        login_page_open.check_changed_url_login()
        assert driver.current_url == self.const.MAIN_PAGE, 'Не прошла авторизация с заглавными буквами'

    @allure.title("L.11 Проверка кнопки показа/скрытия пароля")
    def test_password_visibility_toggle(self, login_page_open):
        with allure.step('Ввести в поле пароль корректные данные'):
            login_page_open.input_password(password0)
        with allure.step('Нажать иконку показа пароля'):
            login_page_open.click_password_toggle()
        with allure.step('Проверить, что пароль отображается открытым текстом'):
            assert login_page_open.get_password_field().get_attribute('type') == 'text', \
                'Пароль не переключился в видимый режим после нажатия на иконку'
        with allure.step('Проверить смену подсказки иконки на "Скрыть пароль"'):
            assert login_page_open.get_password_toggle_label() == 'Скрыть пароль', \
                'Подсказка иконки не сменилась на "Скрыть пароль"'
        with allure.step('Скрыть пароль повторным нажатием на иконку'):
            login_page_open.click_password_toggle()
            assert login_page_open.get_password_field().get_attribute('type') == 'password', \
                'Пароль не переключился в скрытый режим после повторного нажатия на иконку'

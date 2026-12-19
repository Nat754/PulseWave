import allure
import pytest
from data import *
from tests.constant import Links, Messages, TestData, SignUpConstants


@pytest.mark.smoke
@allure.epic(f"Тестирование страницы '{SignUpConstants.TEXT_SIGNUP}'")
class TestSignupPage:
    link = Links
    signup = SignUpConstants
    msg = Messages
    test_data = TestData


    @allure.title("S.1 Регистрация с корректными email и паролем и с согласием на подписку")
    def test_signup_with_correct_data_and_agree(self, signup_page_open, driver, signup_user_cleanup):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        with allure.step('Согласиться на получение новостей и обновлений'):
            signup_page_open.check_box_marketing()
        signup_page_open.click_button_submit()
        with allure.step(f'Получено сообщение необходимости подтвердить регистрацию: "{self.signup.PENDING_MESSAGE}"'):
            assert signup_page_open.get_pending_message() == self.signup.PENDING_MESSAGE, 'Нет сообщения успеха'
        with allure.step('Перейти по ссылке подтверждения регистрации пользователя на email'):
            link = signup_page_open.get_confirm_signup_to_email(email1, password1)
        driver.get(link)
        signup_page_open.wait_account_activated()
        with allure.step(f"Проверить заголовок страницы активации '{self.signup.SUCCESS_TITLE}'"):
            assert signup_page_open.get_title_signup().text == self.signup.SUCCESS_TITLE, \
                'Не открылась страница активированного аккаунта'
        with allure.step(f'Получено сообщение: "{self.signup.WELCOME}"'):
            assert signup_page_open.get_success_message().text == self.signup.WELCOME, 'Нет сообщения успеха'
        signup_page_open.click_ok_button()
        """Удалить зарегистрированного пользователя через настройки профиля"""
        with allure.step('Открыть меню учётной записи и перейти в настройки'):
            signup_page_open.click_button_avatar()
            signup_page_open.click_button_settings()
        with allure.step('Перейти на вкладку "Безопасность"'):
            signup_page_open.click_security_tab()
        with allure.step('Нажать кнопку "Удалить профиль"'):
            signup_page_open.click_delete_profile()
        with allure.step('Ввести текущий пароль для подтверждения удаления'):
            signup_page_open.confirm_delete_profile(password0)



    @allure.title("S.2 Регистрация с корректным email и не совпадающими паролем и подтверждением пароля")
    def test_signup_with_correct_email_and_passwords_not_equal(self, signup_page_open):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля паролем отличным от предыдущего шага'):
            signup_page_open.put_data_to_confirm_password_field(password3)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        signup_page_open.click_button_submit()
        element = signup_page_open.get_error_message()
        with allure.step(f'Получено сообщение об ошибке: "{self.msg.PASSWORDS_NOT_EQUAL_MSG}"'):
            assert element.text == self.msg.PASSWORDS_NOT_EQUAL_MSG, 'Нет сообщения об ошибке'

    @allure.title("S.3 Регистрация с уже зарегистрированным email и корректными паролем и подтверждением пароля")
    def test_signup_with_old_email_and_correct_passwords(self, signup_page_open):
        with allure.step('Заполнить поле email ранее зарегистрированным емайлом'):
            signup_page_open.put_data_to_email_field(email_auth)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        signup_page_open.click_button_submit()
        element = signup_page_open.get_error_message()
        with allure.step(f'Получено сообщение об ошибке: "{self.msg.EXISTING_EMAIL}"'):
            assert element.text == self.msg.EXISTING_EMAIL, 'Нет сообщения об ошибке'

    @allure.title(f"S.4 Проверка текста заголовка '{signup.SIGNUP_PAGE_TITLE}'")
    @pytest.mark.regress
    def test_get_title_signup(self, signup_page_open):
        title = signup_page_open.get_title_signup().text
        assert title == self.signup.SIGNUP_PAGE_TITLE, f'Неверный заголовок "{title}"'

    @pytest.mark.parametrize('css_property, figma, name', signup.CHECK_TITLE)
    @pytest.mark.regress
    def test_get_css_property_title_signup(self, signup_page_open, css_property, figma, name):
        allure.dynamic.title(f"S.5 Проверка {name} заголовка '{self.signup.TEXT_SIGNUP}'")
        element = signup_page_open.get_title_signup()
        mean_css = element.value_of_css_property(css_property)
        assert mean_css == figma, f"Не прошла проверка соответствия {name} заголовка '{self.signup.TEXT_SIGNUP}' макету"

    @allure.title(f"S.6 Окно регистрации сообщение '{msg.PASSWORD_RULES_MSG}'")
    @pytest.mark.smoke
    def test_signup_message_password_rules(self, signup_page_open):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль слабым паролем'):
            signup_page_open.put_data_to_password_field('12345678')
        with allure.step('Заполнить поле подтверждение пароля слабым паролем'):
            signup_page_open.put_data_to_confirm_password_field('12345678')
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        signup_page_open.click_button_submit()
        element = signup_page_open.get_error_message()
        with allure.step(f'Проверить текст сообщения: "{self.msg.PASSWORD_RULES_MSG}"'):
            assert element.text == self.msg.PASSWORD_RULES_MSG, 'Нет сообщения о слабом пароле'
        with allure.step(f'Проверить цвет сообщения: "{self.msg.PASSWORD_RULES_MSG}"'):
            assert element.value_of_css_property('color') == self.signup.PASSWORD_RULES_CSS['color'], \
                'Цвет сообщения о неверном пароле не соответствует макету'
        with allure.step(f'Проверить размер шрифта сообщения: "{self.msg.PASSWORD_RULES_MSG}"'):
            assert element.value_of_css_property('font-size') == self.signup.PASSWORD_RULES_CSS['font-size'], \
                'Размер шрифта сообщения о неверном пароле не соответствует макету'
        with allure.step(f'Проверить насыщенность шрифта сообщения: "{self.msg.PASSWORD_RULES_MSG}"'):
            assert element.value_of_css_property('font-weight') == self.signup.PASSWORD_RULES_CSS['font-weight'], \
                'Насыщенность шрифта сообщения о неверном пароле не соответствует макету'

    @pytest.mark.parametrize('data_email', signup.INCORRECT_EMAIL)
    @allure.title("S.7 Регистрация с некорректным email и сильным паролем и подтверждением пароля")
    def test_signup_with_incorrect_email_and_strong_password(self, signup_page_open, data_email):
        with allure.step('Заполнить поле email некорректными данными'):
            signup_page_open.put_data_to_email_field(data_email)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        with allure.step('Проверить неактивность кнопки регистрации при некорректном email'):
            assert signup_page_open.button_registration_not_active(), \
                'Кнопка регистрации активна при некорректном email'

    @allure.title("S.8 Регистрация с корректными email и паролем без согласия на подписку")
    def test_signup_with_correct_email_and_password(self, signup_page_open, driver, signup_user_cleanup):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        signup_page_open.click_button_submit()
        with allure.step(f'Получено сообщение необходимости подтвердить регистрацию: "{self.signup.PENDING_MESSAGE}"'):
            assert signup_page_open.get_pending_message() == self.signup.PENDING_MESSAGE, 'Нет сообщения успеха'
        with allure.step('Перейти по ссылке подтверждения регистрации пользователя на email'):
            link = signup_page_open.get_confirm_signup_to_email(email1, password1)
        driver.get(link)
        signup_page_open.wait_account_activated()
        with allure.step(f"Проверить заголовок страницы активации '{self.signup.SUCCESS_TITLE}'"):
            assert signup_page_open.get_title_signup().text == self.signup.SUCCESS_TITLE, \
                'Не открылась страница активированного аккаунта'
        with allure.step(f'Получено сообщение: "{self.signup.WELCOME}"'):
            assert signup_page_open.get_success_message().text == self.signup.WELCOME, 'Нет сообщения успеха'
        signup_page_open.click_ok_button()
        """Удалить зарегистрированного пользователя через настройки профиля"""
        with allure.step('Открыть меню учётной записи и перейти в настройки'):
            signup_page_open.click_button_avatar()
            signup_page_open.click_button_settings()
        with allure.step('Перейти на вкладку "Безопасность"'):
            signup_page_open.click_security_tab()
        with allure.step('Нажать кнопку "Удалить профиль"'):
            signup_page_open.click_delete_profile()
        with allure.step('Ввести текущий пароль для подтверждения удаления'):
            signup_page_open.confirm_delete_profile(password0)


    @allure.title("S.9 Регистрация с корректным email и паролем и пустым подтверждением пароля")
    def test_signup_with_correct_email_and_password_without_confirm_password(self, signup_page_open):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Оставить поле подтверждение пароля пустым'):
            signup_page_open.put_data_to_confirm_password_field("")
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        assert signup_page_open.button_registration_not_active(), \
            'Нет проверки на заполнение обязательного поля подтверждение пароля'

    @allure.title("S.10 Регистрация с корректным email и подтверждением пароля и пустым паролем")
    def test_signup_with_correct_email_and_confirm_password_without_password(self, signup_page_open):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Оставить поле пароль пустым'):
            signup_page_open.put_data_to_password_field("")
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        assert signup_page_open.button_registration_not_active(), \
            'Нет проверки на заполнение обязательного поля пароль'

    @allure.title("S.11 Регистрация с пустым email и сильным паролем и подтверждением пароля")
    def test_signup_without_email_and_strong_passwords(self, signup_page_open):
        with allure.step('Оставить поле email пустым'):
            signup_page_open.put_data_to_email_field('')
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        assert signup_page_open.button_registration_not_active(), \
            'Нет проверки на заполнение обязательного поля email'

    @allure.title(f"S.12 Окно регистрации сообщение '{msg.PULSEWAVE_POLICY_MSG}'")
    def test_signup_message_pulsewave_policy(self, signup_page_open):
        element = signup_page_open.check_pulsewave_policy_message()
        with allure.step(f'Проверить текст сообщения: "{self.msg.PULSEWAVE_POLICY_MSG}"'):
            assert element.text == self.msg.PULSEWAVE_POLICY_MSG, \
                f'Нет сообщения: "{self.msg.PULSEWAVE_POLICY_MSG}"'
        with allure.step(f'Проверить цвет сообщения: "{self.msg.PULSEWAVE_POLICY_MSG}"'):
            assert element.value_of_css_property('color') == self.signup.PULSEWAVE_POLICY_CSS['color'], \
                'Цвет сообщения не соответствует макету'
        with allure.step(f'Проверить размер шрифта сообщения: "{self.msg.PULSEWAVE_POLICY_MSG}"'):
            assert element.value_of_css_property('font-size') == self.signup.PULSEWAVE_POLICY_CSS['font-size'], \
                'Размер шрифта сообщения не соответствует макету'
        with allure.step(f'Проверить насыщенность шрифта сообщения: "{self.msg.PULSEWAVE_POLICY_MSG}"'):
            assert element.value_of_css_property('font-weight') == self.signup.PULSEWAVE_POLICY_CSS['font-weight'], \
                'Насыщенность шрифта сообщения не соответствует макету'

    @allure.title(f"S.13 Окно регистрации сообщение '{msg.PULSEWAVE_TERMS_MSG}'")
    def test_signup_message_agreement(self, signup_page_open):
        element = signup_page_open.check_pulsewave_terms_message()
        with allure.step(f'Проверить текст сообщения: "{self.msg.PULSEWAVE_TERMS_MSG}"'):
            assert element.text == self.msg.PULSEWAVE_TERMS_MSG, f'Нет сообщения: "{self.msg.PULSEWAVE_TERMS_MSG}"'
        with allure.step(f'Проверить цвет сообщения: "{self.msg.PULSEWAVE_TERMS_MSG}"'):
            assert element.value_of_css_property('color') == self.signup.PULSEWAVE_TERMS_CSS['color'], \
                'Цвет сообщения не соответствует макету'
        with allure.step(f'Проверить размер шрифта сообщения: "{self.msg.PULSEWAVE_TERMS_MSG}"'):
            assert element.value_of_css_property('font-size') == self.signup.PULSEWAVE_TERMS_CSS['font-size'], \
                'Размер шрифта сообщения не соответствует макету'
        with allure.step(f'Проверить насыщенность шрифта сообщения: "{self.msg.PULSEWAVE_TERMS_MSG}"'):
            assert element.value_of_css_property('font-weight') == self.signup.PULSEWAVE_TERMS_CSS['font-weight'], \
                'Насыщенность шрифта сообщения не соответствует макету'

    @allure.title('S.14 Окно регистрации, проверка перехода на страницу "Политика конфиденциальности"')
    def test_check_redirect_to_policy_service(self, signup_page_open):
        url = signup_page_open.check_agreement_message_policy_service()
        assert url == self.link.PRIVACY, f'Нет перехода на: "{self.link.PRIVACY}"'

    @allure.title('S.15 Окно регистрации, проверка перехода на страницу "Пользовательское соглашение"')
    def test_check_redirect_to_terms_of_service(self, signup_page_open):
        url = signup_page_open.check_agreement_message_terms_of_service()
        assert url == self.link.TERMS, f'Нет перехода на: "{self.link.TERMS}"'

    @pytest.mark.parametrize('data_password', test_data.WEAK_PASSWORD)
    @allure.title("S.16 Регистрация с корректным email и слабым паролем и подтверждением пароля")
    def test_signup_with_weak_password(self, signup_page_open, data_password):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль слабым паролем'):
            signup_page_open.put_data_to_password_field(data_password)
        with allure.step('Заполнить поле подтверждение пароля слабым паролем'):
            signup_page_open.put_data_to_confirm_password_field(data_password)
        with allure.step('Согласиться с условиями использования'):
            signup_page_open.check_box_terms()
        signup_page_open.click_button_submit()
        element = signup_page_open.get_error_message()
        with allure.step(f'Получено сообщение об ошибке: "{self.msg.INVALID_PASSWORD_MSG}"'):
            assert element.text == self.msg.INVALID_PASSWORD_MSG, 'Нет сообщения о слабом пароле'

    @allure.title("S.17 Невозможность регистрации с корректными email и паролем без согласия на обработку данных")
    def test_signup_with_correct_data_and_without_terms(self, signup_page_open):
        with allure.step('Заполнить поле email корректными данными'):
            signup_page_open.put_data_to_email_field(email1)
        with allure.step('Заполнить поле пароль сильным паролем'):
            signup_page_open.put_data_to_password_field(password0)
        with allure.step('Заполнить поле подтверждение пароля сильным паролем'):
            signup_page_open.put_data_to_confirm_password_field(password0)
        assert signup_page_open.button_registration_not_active(), \
            'Кнопка регистрации активна без согласия с условиями использования'

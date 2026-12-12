import allure
import pytest
from tests.constant import Links, HeaderConstant, TestData


@allure.epic("Тестирование Хедера")
@pytest.mark.regress
class TestHeader:
    const = HeaderConstant
    link = Links
    tdata = TestData

    @pytest.mark.parametrize('url', tdata.PAGES_APP)
    @allure.title("H.1 Проверка видимости логотипа в хедере")
    def test_logo_is_visible(self, header_open, driver, url):
        with allure.step("Логотип виден в хедере"):
            assert header_open.get_header_logo().is_displayed(), \
                'Логотип не виден в хедере'

    @pytest.mark.smoke
    @pytest.mark.parametrize('url', tdata.PAGES_APP)
    @allure.title("H.2 Проверка открытия главной страницы в новой вкладке при клике на логотип")
    def test_logo_opens_start_page_in_new_tab(self, header_open, driver, url):
        # Новый фронт: логотип — ссылка на лендинг с target="_blank", открывается в новой вкладке
        windows_before = driver.window_handles
        header_open.get_header_logo().click()
        with allure.step("Произошло открытие новой вкладки"):
            header_open.check_number_of_windows_to_be_equal(len(windows_before) + 1)
            header_open.switch_to_new_window()
        with allure.step("Произошел переход на Главную страницу"):
            assert driver.current_url == self.link.START_PAGE, \
                f'Не произошел переход на главную страницу при клике на лого: {driver.current_url}'
        driver.close()
        driver.switch_to.window(windows_before[0])

    @pytest.mark.parametrize('url', [link.SIGNUP_PAGE, link.PASSWORD_RECOVERY])
    @allure.title(f"H.3 Проверка текста таба '{const.TEXT_LOGIN}'")
    def test_get_text_header_auth_login(self, header_open, url):
        text = header_open.get_header_auth_login().text
        with allure.step(f"Текст таба '{self.const.TEXT_LOGIN}' соответствует макету"):
            assert text == self.const.TEXT_LOGIN, \
                f"Текст таба '{self.const.TEXT_LOGIN}' не соответствует макету"

    @pytest.mark.parametrize('url', [link.LOGIN_PAGE, link.PASSWORD_RECOVERY])
    @allure.title(f"H.4 Проверка текста таба '{const.TEXT_SIGNUP}'")
    def test_get_text_header_auth_signup(self, header_open, url):
        text = header_open.get_header_auth_signup().text
        with allure.step(f"Текст таба '{self.const.TEXT_SIGNUP}' соответствует макету"):
            assert text == self.const.TEXT_SIGNUP, \
                f"Текст таба '{self.const.TEXT_SIGNUP}' не соответствует макету"

    @pytest.mark.smoke
    @pytest.mark.parametrize('url', [link.SIGNUP_PAGE, link.PASSWORD_RECOVERY])
    @allure.title(f"H.5 Проверка перехода на страницу '{link.LOGIN_PAGE}' по табу '{const.TEXT_LOGIN}'")
    def test_click_header_auth_login(self, header_open, driver, url):
        current_url = driver.current_url
        header_open.get_header_auth_login().click()
        header_open.wait_changed_url(current_url)
        with allure.step(f"Произошел переход на страницу '{self.link.LOGIN_PAGE}'"):
            assert driver.current_url.split('?')[0] == self.link.LOGIN_PAGE, \
                f"Не произошел переход на страницу '{self.link.LOGIN_PAGE}': {driver.current_url}"

    @pytest.mark.smoke
    @pytest.mark.parametrize('url', [link.LOGIN_PAGE, link.PASSWORD_RECOVERY])
    @allure.title(f"H.6 Проверка перехода на страницу '{link.SIGNUP_PAGE}' по табу '{const.TEXT_SIGNUP}'")
    def test_click_header_auth_signup(self, header_open, driver, url):
        current_url = driver.current_url
        header_open.get_header_auth_signup().click()
        header_open.wait_changed_url(current_url)
        with allure.step(f"Произошел переход на страницу '{self.link.SIGNUP_PAGE}'"):
            assert driver.current_url.split('?')[0] == self.link.SIGNUP_PAGE, \
                f"Не произошел переход на страницу '{self.link.SIGNUP_PAGE}': {driver.current_url}"

    @pytest.mark.parametrize('url', [link.SIGNUP_PAGE, link.PASSWORD_RECOVERY])
    def test_get_css_property_header_auth_login(self, header_open, url):
        allure.dynamic.title(
            f"H.7 Проверка CSS-свойств таба '{self.const.TEXT_LOGIN}' в хедере на странице '{url}'")
        checks = self.const.CHECK_BUTTON_APP if 'app.' in url else self.const.CHECK_BUTTON
        element = header_open.get_header_auth_login()
        for css_property, figma, name in checks:
            with allure.step(f"Проверить соответствие {name} таба '{self.const.TEXT_LOGIN}' макету"):
                mean_css = element.value_of_css_property(css_property)
                assert mean_css == figma, \
                    f"Не прошла проверка соответствия {name} таба '{self.const.TEXT_LOGIN}' макету: \
                    '{mean_css}' != '{figma}'"

    @pytest.mark.parametrize('url', [link.LOGIN_PAGE, link.PASSWORD_RECOVERY])
    def test_get_css_property_header_auth_signup(self, header_open, url):
        allure.dynamic.title(
            f"H.8 Проверка CSS-свойств таба '{self.const.TEXT_SIGNUP}' в хедере на странице '{url}'")
        checks = self.const.CHECK_BUTTON_APP if 'app.' in url else self.const.CHECK_BUTTON
        element = header_open.get_header_auth_signup()
        for css_property, figma, name in checks:
            with allure.step(f"Проверить соответствие {name} таба '{self.const.TEXT_SIGNUP}' макету"):
                mean_css = element.value_of_css_property(css_property)
                assert mean_css == figma, \
                    f"Не прошла проверка соответствия {name} таба '{self.const.TEXT_SIGNUP}' макету: \
                    '{mean_css}' != '{figma}'"

    @pytest.mark.parametrize('url, active_tab', [
        (link.LOGIN_PAGE, const.TEXT_LOGIN),
        (link.SIGNUP_PAGE, const.TEXT_SIGNUP),
        (link.PASSWORD_RECOVERY, None),
    ])
    @allure.title("H.9 Проверка подсветки активного таба в хедере")
    def test_active_tab_background(self, header_open, driver, url, active_tab):
        allure.dynamic.title(f"H.9 Проверка подсветки активного таба в хедере на странице '{url}'")
        tabs = {self.const.TEXT_LOGIN: header_open.get_header_auth_login(),
                self.const.TEXT_SIGNUP: header_open.get_header_auth_signup()}
        for name, element in tabs.items():
            expected = self.const.TAB_ACTIVE_BG if name == active_tab else self.const.TAB_INACTIVE_BG
            with allure.step(f"Проверить фон таба '{name}' (активный: {name == active_tab})"):
                mean_css = element.value_of_css_property('background-color')
                assert mean_css == expected, \
                    f"Не верный фон таба '{name}': '{mean_css}' != '{expected}'"

    @pytest.mark.parametrize('url', tdata.PAGES_APP)
    @allure.title("H.10 Проверка доступности элементов хедера для клика (защита от перекрытия)")
    def test_header_elements_are_not_covered(self, header_open, driver, url):
        # Регрессия на фронте: хедер с z-index ниже контента перекрывался <main>,
        # и реальные клики по логотипу/табам не попадали в них
        elements = {
            'логотип': header_open.get_header_logo(),
            f"таб '{self.const.TEXT_LOGIN}'": header_open.get_header_auth_login(),
            f"таб '{self.const.TEXT_SIGNUP}'": header_open.get_header_auth_signup(),
        }
        for name, element in elements.items():
            with allure.step(f"Элемент '{name}' в хедере не перекрыт другими элементами"):
                assert header_open.element_is_not_covered(element), \
                    f"Элемент '{name}' в хедере перекрыт другим элементом — клик по нему недоступен"

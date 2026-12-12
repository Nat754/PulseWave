import allure
import pytest
from selenium.common import TimeoutException
from pages.footer import FooterPage
from tests.constant import Links, FooterConstant, TestData


@allure.epic("Тестирование Футера")
@pytest.mark.regress
class TestFooter:
    const = FooterConstant()
    link = Links()
    tdata = TestData

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_all_cookies(self, driver, url):
        allure.dynamic.title(f"F.1 Проверка попапа о принятии файлов cookie на странице {url}")
        with allure.step(f"Открыть страницу '{url}'"):
            page = FooterPage(driver)
            driver.get(url)
        try:
            text = page.get_cookies_text().text
            assert text == self.const.COOKIES_TEXT, f"Неверный текст '{text}'"
            button_ok = page.get_allow_all_cookies().text
            assert button_ok == self.const.COOKIES_BUTTON, f"Неверный текст '{button_ok}'"
            page.get_allow_all_cookies().click()
            assert page.check_cookies_text(), 'Не закрылось сообщение о принятии файлов cookies'
        except TimeoutException:
            print('На странице нет сообщения о принятии файлов cookies')

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_footer_link(self, footer_open, url):
        allure.dynamic.title(f"F.2 Проверка списка ссылок в футере на странице '{url}'")
        expected = self.const.FOOTER_LIST_APP if 'app.' in url else self.const.FOOTER_LIST
        items = footer_open.get_footer_list()
        assert items == expected, f"Неверный футер на странице '{url}': '{items}'"

    @allure.title(f"F.3 Проверка элемента '{FooterConstant.EMAIL_TEXT}' в футере")
    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_footer_email(self, url, footer_open):
        text = footer_open.get_footer_email().text
        assert text == self.const.EMAIL_TEXT, f"email адрес '{text}' неверный"
        link = footer_open.get_footer_email_hover().get_attribute("href")
        assert link == self.const.EMAIL_TEXT_HOVER, f"Неверный вызов '{link}'"

    @allure.title(f"F.4 Проверка года © PulseWave, {FooterConstant.YEAR_COOPERATION} в футере")
    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_year_cooperation(self, footer_open, url):
        year = int(footer_open.get_footer_cooperation().text[-4:])
        with allure.step(f"Проверить актуальность года элемента '{self.const.TEXT_COOPERATION}'"):
            assert year == self.const.YEAR_COOPERATION, f"Пора поменять год '{year}', \
                уже '{self.const.YEAR_COOPERATION}'"

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_css_property_footer_email(self, footer_open, url):
        allure.dynamic.title(f"F.5 Проверка CSS-свойств надписи '{self.const.EMAIL_TEXT}' в футере на странице '{url}'")
        checks = self.const.CHECK_TEXT_APP if 'app.' in url else self.const.CHECK_TEXT
        element = footer_open.get_footer_email()
        for css_property, figma, name in checks:
            with allure.step(f"Проверить соответствие {name} надписи '{self.const.EMAIL_TEXT}' макету"):
                mean_css = element.value_of_css_property(css_property)
                assert mean_css == figma, \
                    f"Не прошла проверка соответствия {name} надписи '{self.const.EMAIL_TEXT}' макету: \
                    '{mean_css}' != '{figma}'"

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_css_property_footer_cooperation(self, footer_open, url):
        allure.dynamic.title(f"F.6 Проверка CSS-свойств надписи '{self.const.TEXT_COOPERATION}' в футере на странице '{url}'")
        checks = self.const.CHECK_TEXT_APP if 'app.' in url else self.const.CHECK_TEXT
        element = footer_open.get_footer_cooperation()
        for css_property, figma, name in checks:
            with allure.step(f"Проверить соответствие {name} надписи '{self.const.TEXT_COOPERATION}' макету"):
                mean_css = element.value_of_css_property(css_property)
                assert mean_css == figma, \
                    f"Не прошла проверка соответствия {name} надписи '{self.const.TEXT_COOPERATION}' макету: \
                    '{mean_css}' != '{figma}'"

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_footer_linkedin(self, footer_open, url):
        allure.dynamic.title(f"F.7 Проверка значка LinkedIn на странице '{url}' в футере")
        assert footer_open.get_footer_linkedin(), f"Нет значка LinkedIn на странице '{url}' в футере"

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_footer_linkedin_is_clickable(self, footer_open, url):
        allure.dynamic.title(f"F.8 Проверка кликабельности значка LinkedIn на странице '{url}' в футере")
        assert footer_open.linkedin_is_clickable(), \
            f"Значок LinkedIn некликабельный на странице '{url}' в футере"

    @pytest.mark.parametrize('url', tdata.PAGES_ALL)
    def test_get_footer_linkedin_href(self, footer_open, url):
        allure.dynamic.title(f"F.9 Проверка перехода в LinkedIn на странице '{url}' в футере")
        li_href = footer_open.get_footer_linkedin().get_attribute('href')
        assert li_href == self.link.LI_URL, f"Нет перехода в LinkedIn на странице '{url}' в футере"

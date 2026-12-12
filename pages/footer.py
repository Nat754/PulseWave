import allure
from locators.footer_locators import FooterLocators
from pages.base_page import BasePage
from tests.constant import FooterConstant, Links


class FooterPage(BasePage):
    footer = FooterConstant()
    locator = FooterLocators()
    link = Links

    def is_app_page(self):
        """Новый фронт (приложение app.pulsewave.ru): свой футер и попап cookie,
        в отличие от лендинга pulsewave.ru"""
        return 'app.' in self.driver.current_url

    @allure.step(f"Проверка видимости ссылки '{footer.LICENSE_LINK}' в футере")
    def get_footer_license(self):
        return self.element_is_visible(self.locator.LICENSE)

    @allure.step(f"Проверка видимости заголовка '{footer.LICENSE_TITLE}'")
    def get_license_title(self):
        return self.element_is_visible(self.locator.LICENSE_TITLE)

    @allure.step(f"Получить элемент '{footer.EMAIL_TEXT}' в футере")
    def get_footer_email(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.EMAIL_APP)
        return self.element_is_visible(self.locator.EMAIL)

    @allure.step(f"Проверка ссылки для открытия почтового приложения у элемента '{footer.EMAIL_TEXT_HOVER}' в футере")
    def get_footer_email_hover(self):
        return self.element_is_visible(self.locator.EMAIL_HOVER)

    @allure.step(f"Получить элемент '{footer.TEXT_COOPERATION}' в футере")
    def get_footer_cooperation(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.COOPERATION_APP)
        return self.element_is_visible(self.locator.COOPERATION)

    @allure.step(f"Получить кнопку '{footer.COOKIES_BUTTON}' "
                 f"в сообщении о принятии файлов cookie")
    def get_allow_all_cookies(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.ALLOW_ALL_COOKIES_APP)
        return self.element_is_visible(self.locator.ALLOW_ALL_COOKIES)

    @allure.step("Получить сообщение о принятии файлов cookie")
    def get_cookies_text(self):
        if self.is_app_page():
            return self.element_is_visible(self.locator.COOKIES_TEXT_APP)
        return self.element_is_visible(self.locator.COOKIES_TEXT)

    @allure.step("Проверить закрытие сообщения о принятии файлов cookie")
    def check_cookies_text(self):
        if self.is_app_page():
            return self.element_is_not_visible(self.locator.COOKIES_TEXT_APP)
        return self.element_is_not_visible(self.locator.COOKIES_TEXT)

    @allure.step("Проверка перехода по ссылке для просмотра информации о файлах cookie")
    def get_cookies_link(self):
        return self.element_is_visible(self.locator.COOKIES_LINK).click()

    @allure.step("Получить значок LinkedIn в футере")
    def get_footer_linkedin(self):
        return self.element_is_visible(self.locator.LINKEDIN_BUTTON)

    @allure.step("Проверить кликабельность значка LinkedIn в футере")
    def linkedin_is_clickable(self):
        return self.element_is_clickable(self.locator.LINKEDIN_BUTTON)

    @allure.step("Получить список текстов элементов в футере")
    def get_footer_list(self):
        if self.is_app_page():
            items = self.elements_are_visible(self.locator.FOOTER_ITEMS_APP)
            return [item.text for item in items if item.text.strip()]
        return [item.text for item in self.elements_are_visible(self.locator.FOOTER)]

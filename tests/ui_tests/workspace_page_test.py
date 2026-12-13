import time
import allure
import pytest
from selenium.common import TimeoutException
from tests.constant import Links, Messages, WorkspaceConstant
from pages.workspace_page import WorkspacePage


@pytest.mark.smoke
@allure.epic(f"Тестирование страницы '{WorkspaceConstant.WORKSPACE_TITLE}'")
class TestWorkspacePage:
    const = Links()
    wsconst = WorkspaceConstant()
    message = Messages()

    @allure.title("W.1 Проверка перехода в рабочее пространство авторизованного пользователя")
    def test_auth_user_redirect_to_workspace(self, auth_user, driver):
        with allure.step('Авторизоваться пользователем'):
            link = driver.current_url
        with allure.step('Проверить переход в рабочее пространство'):
            assert link == self.const.WORKSPACE, 'Не произошел переход в рабочее пространство'

    @allure.title("W.2 Проверка заголовка рабочего пространства")
    @pytest.mark.regress
    def test_auth_user_get_title_workspace(self, auth_user, driver):
        with allure.step('Авторизоваться пользователем'):
            title = driver.title
        with allure.step('Проверить заголовок рабочее пространство'):
            assert title == self.wsconst.WORKSPACE_PAGE_TITLE, 'Неверный заголовок'

    @allure.title("W.3 Проверка видимости аватара")
    def test_avatar_is_visible(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Проверить видимость аватара'):
            assert page.get_avatar_is_visible(), 'Не отображается аватар'

    @allure.title("W.4 Проверка что авторизованный пользователь попадает в Рабочие пространства")
    @pytest.mark.regress
    def test_auth_user_into_workspace(self, auth_user, driver):
        url = driver.current_url
        with allure.step('Проверить что авторизованный пользователь попадает в Рабочие пространства'):
            assert url == self.const.WORKSPACE, 'Авторизованный пользователь не попал в Рабочие пространства'

    @allure.title("W.5 Проверка что авторизованный пользователь может выйти из аккаунта")
    def test_auth_user_logout(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть меню учётной записи и выбрать "Выйти"'):
            page.click_avatar()
            page.click_logout_menu_item()
        with allure.step('Проверить диалог подтверждения выхода'):
            assert page.get_exit_dialog(), 'Не отобразился диалог выхода из аккаунта'
            assert page.get_exit_dialog_title() == self.message.EXIT_CONFIRM_TITLE, 'Неверный заголовок диалога'
            assert page.get_exit_dialog_desc() == self.message.EXIT_CONFIRM_DESC, 'Неверный текст диалога'
        with allure.step('Подтвердить выход из аккаунта'):
            page.confirm_logout()
        with allure.step('Проверить переход на страницу входа'):
            url = page.wait_changed_url(driver.current_url)
            assert url == self.const.LOGIN_PAGE, 'Авторизованный пользователь не вышел из аккаунта'

    @allure.title(f"W.6 Проверка перехода в {wsconst.WORKSPACE_TITLE} по ссылке {message.TO_MAIN_TEXT}")
    def test_link_to_main(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть меню учётной записи и перейти в "Настройки"'):
            page.click_avatar()
            page.click_settings_menu_item()
        with allure.step('Проверить видимость ссылки на рабочие пространства'):
            text = page.get_link_to_main().text
        with allure.step(f'Проверка текста ссылки {self.message.TO_MAIN_TEXT}'):
            assert text == self.message.TO_MAIN_TEXT, f'ОР: {self.message.TO_MAIN_TEXT}, ФР: {text}'

    @allure.title("W.7 Проверка видимости заголовка 'Рабочие пространства'")
    @pytest.mark.regress
    def test_check_right_title(self, auth_user, driver):
        page = WorkspacePage(driver)
        title = page.get_title_main_workspace().text
        with allure.step('Проверить заголовок "Рабочие пространства"'):
            assert title == self.wsconst.MAIN_WORKSPACE_TITLE, 'Не отображается заголовок "Рабочие пространства"'

    @allure.title(f"W.8 Проверка некликабельности кнопки '{wsconst.READ_ALL_BUTTON_TEXT}' без непрочитанных уведомлений")
    def test_check_read_all_button_is_not_visible(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть поповер уведомлений'):
            page.open_notifications()
        with allure.step('Включить фильтр "Непрочитанные"'):
            if not page.is_toggle_checked():
                page.get_toggle_is_visible().click()
                time.sleep(1)
        with allure.step('Отметить все уведомления как прочитанные, если они есть'):
            try:
                page.get_notifications_are_visible()
                page.click_read_all_button()
                time.sleep(1)
            except TimeoutException:
                pass
        with allure.step('Проверить некликабельность кнопки'):
            assert page.get_read_all_button_is_not_visible(), (f"Кнопка '{self.wsconst.READ_ALL_BUTTON_TEXT}' активна "
                                                               f"без непрочитанных уведомлений")

    @allure.title("W.9 Проверка возможности переключить фильтр 'Непрочитанные'")
    def test_check_toggle_read(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть поповер уведомлений'):
            page.open_notifications()
        with allure.step('Запомнить цвет переключателя и переключить его'):
            toggle = page.get_toggle_is_visible()
            color_old = toggle.value_of_css_property('background-color')
            toggle.click()
            time.sleep(1)
        with allure.step('Проверить смену цвета переключателя'):
            toggle = page.get_toggle_is_visible()
            color_new = toggle.value_of_css_property('background-color')
            assert color_old != color_new, 'Не сменился цвет переключателя уведомлений'

    @allure.title("W.10 Проверка цвета переключателя 'Непрочитанные'")
    @pytest.mark.regress
    def test_check_toggle_color(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть поповер уведомлений'):
            page.open_notifications()
        with allure.step('Проверить цвет переключателя'):
            color = page.get_toggle_is_visible().value_of_css_property('background-color')
            assert color in self.wsconst.TOGGLE_COLOR, 'Неверный цвет переключателя уведомлений'

    @allure.title("W.11 Проверка видимости уведомлений")
    def test_check_notifications(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть поповер уведомлений'):
            page.open_notifications()
        with allure.step('Проверить наличие уведомлений, при необходимости показать прочитанные'):
            try:
                notifications = [_.text for _ in page.get_notifications_are_visible()]
            except TimeoutException:
                page.get_toggle_is_visible().click()
                time.sleep(1)
                notifications = [_.text for _ in page.get_notifications_are_visible()]
        with allure.step('Проверить что уведомления отображаются'):
            assert notifications, 'Нет сообщений'

    @allure.title("W.12 Проверка прочтения уведомлений")
    def test_check_no_notifications(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть поповер уведомлений'):
            page.open_notifications()
        with allure.step('Включить фильтр "Непрочитанные"'):
            if not page.is_toggle_checked():
                page.get_toggle_is_visible().click()
                time.sleep(1)
        with allure.step('Отметить все уведомления как прочитанные'):
            try:
                page.get_notifications_are_visible()
                page.click_read_all_button()
                time.sleep(1)
            except TimeoutException:
                pass
        with allure.step('Проверить сообщение об отсутствии непрочитанных уведомлений'):
            text = page.get_no_notifications_is_visible().text
            assert text == self.wsconst.NO_NOTIFICATIONS, 'Не удалось прочитать уведомления'

    @allure.title("W.13 Проверка видимости рабочих пространств на главной странице")
    def test_get_workspaces(self, auth_user, driver):
        with allure.step('Проверить видимость карточек рабочих пространств'):
            cards = auth_user.get_workspace_cards()
        with allure.step('Проверить названия рабочих пространств'):
            workspaces = [item.text for item in auth_user.get_workspace_titles()]
            assert cards and workspaces, 'Нет рабочих пространств'
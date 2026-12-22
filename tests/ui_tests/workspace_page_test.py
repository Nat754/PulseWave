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

    @allure.title("W.14 Проверка создания рабочего пространства с корректным названием")
    @pytest.mark.regress
    def test_create_workspace(self, auth_user, driver, workspace_cleanup):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} {int(time.time())}'
        workspace_cleanup.append(name)
        with allure.step('Открыть диалог создания рабочего пространства'):
            page.open_create_workspace_dialog()
            assert page.get_workspace_dialog_title() == self.wsconst.CREATE_DIALOG_TITLE, \
                'Неверный заголовок диалога создания'
        with allure.step(f'Создать рабочее пространство "{name}"'):
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Проверить, что рабочее пространство отображается на странице'):
            assert page.is_workspace_present(name), f'Рабочее пространство "{name}" не создано'

    @allure.title("W.15 Проверка неактивности кнопки создания при пустом названии")
    def test_create_workspace_empty_name(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть диалог создания рабочего пространства'):
            page.open_create_workspace_dialog()
        with allure.step('Проверить неактивность кнопки "Создать" при пустом названии'):
            assert not page.is_workspace_submit_enabled(), \
                'Кнопка "Создать" активна при пустом названии'
        with allure.step('Проверить неактивность кнопки при названии из пробелов'):
            page.input_workspace_name('   ')
            assert not page.is_workspace_submit_enabled(), \
                'Кнопка "Создать" активна при названии из пробелов'
        with allure.step('Отменить диалог'):
            page.cancel_workspace_dialog()

    @allure.title(f"W.16 Проверка ошибки при создании рабочего пространства с названием более "
                  f"{wsconst.NAME_MAX_LENGTH} символов")
    def test_create_workspace_max_length(self, auth_user, driver):
        page = WorkspacePage(driver)
        with allure.step('Открыть диалог создания рабочего пространства'):
            page.open_create_workspace_dialog()
        with allure.step(f'Ввести название из {self.wsconst.NAME_MAX_LENGTH + 1} символов'):
            page.input_workspace_name('А' * (self.wsconst.NAME_MAX_LENGTH + 1))
            page.click_workspace_submit()
        with allure.step('Проверить сообщение об ограничении по количеству символов'):
            error = page.get_workspace_form_error()
            assert error == self.wsconst.NAME_MAX_LENGTH_ERROR, \
                f'ОР: {self.wsconst.NAME_MAX_LENGTH_ERROR}, ФР: {error}'
        with allure.step('Проверить, что диалог остаётся открытым, и отменить его'):
            assert page.get_workspace_dialog_title() == self.wsconst.CREATE_DIALOG_TITLE, \
                'Диалог закрылся после невалидного названия'
            page.cancel_workspace_dialog()

    @allure.title("W.17 Проверка создания рабочего пространства со спецсимволами и эмодзи в названии")
    def test_create_workspace_special_chars(self, auth_user, driver, workspace_cleanup):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} 🚀!@№%;"'
        workspace_cleanup.append(name)
        with allure.step('Открыть диалог создания рабочего пространства'):
            page.open_create_workspace_dialog()
        with allure.step(f'Создать рабочее пространство "{name}"'):
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Проверить, что рабочее пространство отображается на странице'):
            assert page.is_workspace_present(name), \
                f'Рабочее пространство "{name}" не создано'

    @allure.title("W.18 Проверка переименования рабочего пространства")
    @pytest.mark.regress
    def test_rename_workspace(self, auth_user, driver, workspace_cleanup):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} {int(time.time())}'
        new_name = f'{name} (изменено)'
        workspace_cleanup.extend([name, new_name])
        with allure.step('Создать рабочее пространство через диалог создания'):
            page.open_create_workspace_dialog()
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Открыть диалог переименования рабочего пространства'):
            page.open_rename_workspace_dialog(name)
            assert page.get_workspace_dialog_title() == self.wsconst.RENAME_DIALOG_TITLE, \
                'Неверный заголовок диалога переименования'
        with allure.step(f'Переименовать в "{new_name}"'):
            page.input_workspace_name(new_name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Проверить, что рабочее пространство отображается с новым названием'):
            assert page.is_workspace_present(new_name), \
                f'Рабочее пространство не переименовано в "{new_name}"'
            assert page.workspace_is_deleted(name), \
                f'Рабочее пространство со старым названием "{name}" всё ещё на странице'

    @allure.title("W.19 Проверка неактивности кнопки сохранения при пустом названии при переименовании")
    def test_rename_workspace_empty_name(self, auth_user, driver, workspace_cleanup):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} {int(time.time())}'
        workspace_cleanup.append(name)
        with allure.step('Создать рабочее пространство через диалог создания'):
            page.open_create_workspace_dialog()
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Открыть диалог переименования и очистить название'):
            page.open_rename_workspace_dialog(name)
            page.input_workspace_name('')
        with allure.step('Проверить неактивность кнопки "Сохранить"'):
            assert not page.is_workspace_submit_enabled(), \
                'Кнопка "Сохранить" активна при пустом названии'
        with allure.step('Отменить диалог'):
            page.cancel_workspace_dialog()

    @allure.title(f"W.20 Проверка ошибки при переименовании рабочего пространства в название более "
                  f"{wsconst.NAME_MAX_LENGTH} символов")
    def test_rename_workspace_max_length(self, auth_user, driver, workspace_cleanup):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} {int(time.time())}'
        workspace_cleanup.append(name)
        with allure.step('Создать рабочее пространство через диалог создания'):
            page.open_create_workspace_dialog()
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
        with allure.step('Открыть диалог переименования и ввести название более 50 символов'):
            page.open_rename_workspace_dialog(name)
            page.input_workspace_name('Б' * (self.wsconst.NAME_MAX_LENGTH + 1))
            page.click_workspace_submit()
        with allure.step('Проверить сообщение об ограничении по количеству символов'):
            error = page.get_workspace_form_error()
            assert error == self.wsconst.NAME_MAX_LENGTH_ERROR, \
                f'ОР: {self.wsconst.NAME_MAX_LENGTH_ERROR}, ФР: {error}'
        with allure.step('Отменить диалог'):
            page.cancel_workspace_dialog()

    @allure.title("W.21 Проверка удаления рабочего пространства")
    @pytest.mark.regress
    def test_delete_workspace(self, auth_user, driver):
        page = WorkspacePage(driver)
        name = f'{self.wsconst.TEST_NAME_PREFIX} {int(time.time())}'
        with allure.step('Создать рабочее пространство через диалог создания'):
            page.open_create_workspace_dialog()
            page.input_workspace_name(name)
            page.click_workspace_submit()
            page.workspace_dialog_is_closed()
            assert page.is_workspace_present(name), f'Рабочее пространство "{name}" не создано'
        with allure.step('Открыть диалог удаления рабочего пространства'):
            page.open_delete_workspace_dialog(name)
            assert page.get_workspace_dialog_title() == self.wsconst.DELETE_DIALOG_TITLE, \
                'Неверный заголовок диалога удаления'
            desc = page.get_workspace_dialog_desc()
            expected_desc = self.wsconst.DELETE_DIALOG_DESC_TEMPLATE.format(name=name)
            assert desc == expected_desc, f'ОР: {expected_desc}, ФР: {desc}'
        with allure.step('Подтвердить удаление'):
            page.confirm_delete_workspace()
        with allure.step('Проверить, что рабочее пространство исчезло со страницы'):
            assert page.workspace_is_deleted(name), \
                f'Рабочее пространство "{name}" не удалено'
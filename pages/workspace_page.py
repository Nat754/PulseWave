from pages.base_page import BasePage
import allure
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from locators.workspace_locators import WorkspaceLocators


class WorkspacePage(BasePage):
    locator = WorkspaceLocators()

    @allure.step("Проверка видимости аватара (кнопки меню учётной записи)")
    def get_avatar_is_visible(self):
        return self.element_is_visible(self.locator.AVATAR_ICON)

    @allure.step("Проверка видимости ссылки 'Рабочие пространства' на странице настроек")
    def get_link_to_main(self):
        return self.element_is_visible(self.locator.TO_MAIN_LINK)

    @allure.step("Проверка видимости заголовка 'Рабочие пространства'")
    def get_title_main_workspace(self):
        return self.element_is_visible(self.locator.MAIN_TITLE)

    @allure.step("Проверка отсутствия лоадера")
    def loader_is_not_visible(self):
        return self.element_is_not_visible(self.locator.LOADER)

    @allure.step("Проверка видимости колокольчика уведомлений на главной странице")
    def get_notify_button_is_visible(self):
        self.element_is_present(self.locator.NOTIFY)
        return self.element_is_clickable(self.locator.NOTIFY)

    @allure.step("Открыть поповер уведомлений")
    def open_notifications(self):
        self.get_notify_button_is_visible().click()
        return self.element_is_visible(self.locator.POPOVER_CONTENT)

    @allure.step("Проверка видимости и кликабельности переключателя 'Непрочитанные'")
    def get_toggle_is_visible(self):
        self.element_is_present(self.locator.TOGGLE)
        return self.element_is_clickable(self.locator.TOGGLE)

    @allure.step("Проверка состояния переключателя 'Непрочитанные' (включён)")
    def is_toggle_checked(self):
        return self.get_toggle_is_visible().get_attribute('aria-checked') == 'true'

    @allure.step("Проверка видимости сообщений уведомлений")
    def get_notifications_are_visible(self):
        self.timeout = 2
        return self.elements_are_present(self.locator.NOTIFICATIONS)

    @allure.step("Проверка видимости сообщения 'Нет непрочитанных уведомлений'")
    def get_no_notifications_is_visible(self):
        return self.element_is_present(self.locator.NO_NOTIFICATIONS)

    @allure.step("Проверка видимости кнопки 'Отметить все как прочитанные'")
    def get_read_all_button_is_visible(self):
        return self.element_is_present(self.locator.READ_ALL_BUTTON)

    @allure.step("Проверка некликабельности кнопки 'Отметить все как прочитанные'")
    def get_read_all_button_is_not_visible(self):
        return self.element_is_not_clickable(self.locator.READ_ALL_BUTTON)

    @allure.step("Кликнуть 'Отметить все как прочитанные'")
    def click_read_all_button(self):
        self.element_is_clickable(self.locator.READ_ALL_BUTTON).click()

    @allure.step("Открыть меню учётной записи")
    def click_avatar(self):
        self.element_is_clickable(self.locator.AVATAR_ICON).click()

    @allure.step("Кликнуть пункт меню 'Настройки'")
    def click_settings_menu_item(self):
        self.element_is_clickable(self.locator.SETTINGS_MENU_ITEM).click()

    @allure.step("Кликнуть пункт меню 'Выйти'")
    def click_logout_menu_item(self):
        # Пункт меню — div с role="menuitem"; обычный клик может не сработать, кликаем через JS
        self.find_element_and_click(self.locator.LOGOUT_MENU_ITEM)

    @allure.step("Проверить видимость диалога выхода из аккаунта")
    def get_exit_dialog(self):
        return self.element_is_visible(self.locator.EXIT_DIALOG)

    @allure.step("Получить заголовок диалога выхода из аккаунта")
    def get_exit_dialog_title(self):
        return self.element_is_visible(self.locator.EXIT_DIALOG_TITLE).text

    @allure.step("Получить описание диалога выхода из аккаунта")
    def get_exit_dialog_desc(self):
        return self.element_is_visible(self.locator.EXIT_DIALOG_DESC).text

    @allure.step("Подтвердить выход из аккаунта")
    def confirm_logout(self):
        self.element_is_clickable(self.locator.EXIT_DIALOG_CONFIRM).click()

    @allure.step("Проверка видимости карточек рабочих пространств")
    def get_workspace_cards(self):
        return self.elements_are_visible(self.locator.WORKSPACE_CARDS)

    @allure.step("Получить названия рабочих пространств на главной")
    def get_workspace_titles(self):
        return self.elements_are_visible(self.locator.WORKSPACE_TITLES)

    # ---------- Создание / переименование / удаление рабочего пространства ----------

    @allure.step("Открыть меню 'Создать' и выбрать 'Создать рабочее пространство'")
    def open_create_workspace_dialog(self):
        self.element_is_clickable(self.locator.CREATE_MENU_TRIGGER).click()
        self.element_is_clickable(self.locator.CREATE_WORKSPACE_MENU_LINK).click()
        return self.element_is_visible(self.locator.WORKSPACE_NAME_INPUT)

    @allure.step("Получить заголовок диалога рабочего пространства")
    def get_workspace_dialog_title(self):
        return self.element_is_visible(self.locator.WORKSPACE_DIALOG_TITLE).text

    @allure.step("Получить описание из диалога рабочего пространства")
    def get_workspace_dialog_desc(self):
        return self.element_is_visible(self.locator.WORKSPACE_DIALOG_DESC).text

    @allure.step("Ввести название рабочего пространства")
    def input_workspace_name(self, name):
        field = self.element_is_visible(self.locator.WORKSPACE_NAME_INPUT)
        field.clear()
        field.send_keys(name)
        return field

    @allure.step("Проверить активность кнопки отправки формы рабочего пространства")
    def is_workspace_submit_enabled(self):
        return self.element_is_present(self.locator.WORKSPACE_FORM_SUBMIT) \
            .get_attribute('disabled') is None

    @allure.step("Нажать кнопку отправки формы рабочего пространства")
    def click_workspace_submit(self):
        self.element_is_clickable(self.locator.WORKSPACE_FORM_SUBMIT).click()

    @allure.step("Дождаться закрытия диалога рабочего пространства")
    def workspace_dialog_is_closed(self):
        old_timeout = self.timeout
        self.timeout = 15
        try:
            self.element_is_not_visible(self.locator.WORKSPACE_NAME_INPUT)
        finally:
            self.timeout = old_timeout

    @allure.step("Отменить диалог рабочего пространства")
    def cancel_workspace_dialog(self):
        self.element_is_clickable(self.locator.WORKSPACE_FORM_CANCEL).click()

    @allure.step("Получить сообщение об ошибке валидации поля названия")
    def get_workspace_form_error(self):
        return self.element_is_visible(self.locator.WORKSPACE_FORM_ERROR).text

    @allure.step("Получить карточку рабочего пространства по названию")
    def get_workspace_card(self, name):
        return self.element_is_visible(self.locator.workspace_card_by_title(name))

    @allure.step("Проверить присутствие рабочего пространства на странице")
    def is_workspace_present(self, name):
        old_timeout = self.timeout
        self.timeout = 10
        try:
            self.elements_are_present(self.locator.workspace_card_by_title(name))
            return True
        except TimeoutException:
            return False
        finally:
            self.timeout = old_timeout

    @allure.step("Дождаться исчезновения рабочего пространства со страницы")
    def workspace_is_deleted(self, name):
        """Ждём исчезновения карточки рабочего пространства со страницы: карточка
        исчезает из DOM только после ответа сервера (при удалении кнопка 'Удалить'
        это время показывает спиннер). В отличие от is_workspace_present, который
        при наличии карточки возвращает True сразу и не даёт изменению завершиться."""
        old_timeout = self.timeout
        self.timeout = 30
        try:
            self.element_is_not_visible(self.locator.workspace_card_by_title(name))
            return True
        except TimeoutException:
            return False
        finally:
            self.timeout = old_timeout

    @allure.step("Открыть диалог переименования рабочего пространства")
    def open_rename_workspace_dialog(self, name):
        card = self.get_workspace_card(name)
        card.find_element(By.XPATH, self.locator.RENAME_WORKSPACE_BUTTON[1]).click()
        return self.element_is_visible(self.locator.WORKSPACE_NAME_INPUT)

    @allure.step("Открыть диалог удаления рабочего пространства")
    def open_delete_workspace_dialog(self, name):
        card = self.get_workspace_card(name)
        card.find_element(By.XPATH, self.locator.DELETE_WORKSPACE_BUTTON[1]).click()
        return self.element_is_visible(self.locator.WORKSPACE_DIALOG_TITLE)

    @allure.step("Подтвердить удаление рабочего пространства")
    def confirm_delete_workspace(self):
        self.element_is_clickable(self.locator.DELETE_WORKSPACE_CONFIRM).click()
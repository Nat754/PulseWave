from pages.base_page import BasePage
import allure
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
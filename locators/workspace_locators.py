from selenium.webdriver.common.by import By


class WorkspaceLocators:
    # Локаторы нового фронта (app.pulsewave.ru)

    # Аватар — кнопка меню учётной записи в шапке
    AVATAR_ICON = (By.CSS_SELECTOR, '[aria-label="Меню учётной записи"]')
    # Колокольчик уведомлений в шапке
    NOTIFY = (By.CSS_SELECTOR, '[aria-label="Уведомления"]')
    # Поповер уведомлений (reka-ui)
    POPOVER_CONTENT = (By.CSS_SELECTOR, '[data-slot="popover-content"]')
    # Переключатель 'Непрочитанные' внутри поповера
    TOGGLE = (By.CSS_SELECTOR, '[data-slot="popover-content"] [data-slot="switch"]')
    # Кнопка 'Отметить все как прочитанные' внутри поповера
    READ_ALL_BUTTON = (By.XPATH, '//div[@data-slot="popover-content"]//button[contains(., "Отметить все как прочитанные")]')
    # Карточка одного уведомления в списке
    NOTIFICATIONS = (By.CSS_SELECTOR, '[data-slot="popover-content"] article')
    # Пустое состояние списка непрочитанных
    NO_NOTIFICATIONS = (By.XPATH, '//div[@data-slot="popover-content"]//p[contains(., "Нет непрочитанных уведомлений")]')
    # Главный заголовок страницы
    MAIN_TITLE = (By.CSS_SELECTOR, '#app-main-scroll h1')
    # Карточки рабочих пространств на главной
    WORKSPACE_CARDS = (By.CSS_SELECTOR, 'section[id^="workspace-"]')
    WORKSPACE_TITLES = (By.CSS_SELECTOR, 'h2[id^="workspace-title-"]')
    # Пункты меню учётной записи (reka dropdown: a/div с role="menuitem")
    SETTINGS_MENU_ITEM = (By.XPATH, '//*[@role="menuitem"][contains(., "Настройки")]')
    LOGOUT_MENU_ITEM = (By.XPATH, '//*[@role="menuitem"][contains(., "Выйти")]')
    # Диалог выхода из аккаунта
    EXIT_DIALOG = (By.CSS_SELECTOR, '[data-slot="dialog-content"]')
    EXIT_DIALOG_TITLE = (By.CSS_SELECTOR, '[data-slot="dialog-title"]')
    EXIT_DIALOG_DESC = (By.XPATH, '//div[@data-slot="dialog-content"]//p')
    EXIT_DIALOG_CONFIRM = (By.XPATH, '//div[@data-slot="dialog-content"]//button[normalize-space(.)="Выйти"]')
    # Ссылка 'Рабочие пространства' на странице настроек (возврат к пространствам)
    TO_MAIN_LINK = (By.XPATH, '//a[normalize-space(.)="Рабочие пространства"]')
    # Лоадер (на новом фронте отсутствует — используется фикстурой auth_user)
    LOADER = (By.CSS_SELECTOR, '.loader .icon')
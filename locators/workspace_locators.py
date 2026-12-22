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

    # ---------- Создание / переименование / удаление рабочего пространства ----------

    # Кнопка 'Создать' в верхнем меню (reka navigation-menu)
    CREATE_MENU_TRIGGER = (By.XPATH, '//button[normalize-space(.)="Создать"]')
    # Пункт меню 'Создать рабочее пространство'
    CREATE_WORKSPACE_MENU_LINK = (By.XPATH,
                                  '//div[@data-slot="navigation-menu-content"]'
                                  '//button[contains(., "Создать рабочее пространство")]')
    # Диалог создания/переименования/удаления рабочего пространства
    WORKSPACE_DIALOG = (By.CSS_SELECTOR, '[data-slot="dialog-content"]')
    WORKSPACE_DIALOG_TITLE = (By.CSS_SELECTOR, '[data-slot="dialog-content"] [data-slot="dialog-title"]')
    # Описание в диалоге удаления
    WORKSPACE_DIALOG_DESC = (By.XPATH, '//div[@data-slot="dialog-content"]//p')
    # Поле названия в форме рабочего пространства (id формы — workspace-form)
    WORKSPACE_NAME_INPUT = (By.ID, 'workspace-form-name')
    # Кнопка отправки формы ('Создать' / 'Сохранить')
    WORKSPACE_FORM_SUBMIT = (By.XPATH, '//form[@id="workspace-form"]//button[@data-slot="button"]')
    # Кнопка 'Отмена' в форме рабочего пространства
    WORKSPACE_FORM_CANCEL = (By.XPATH, '//form[@id="workspace-form"]//button[contains(., "Отмена")]')
    # Сообщение об ошибке валидации поля названия
    WORKSPACE_FORM_ERROR = (By.CSS_SELECTOR, '[data-slot="field-error"]')
    # Кнопка подтверждения удаления в диалоге удаления (destructive-вариант)
    DELETE_WORKSPACE_CONFIRM = (By.XPATH,
                                '//div[@data-slot="dialog-content"]'
                                '//button[@data-variant="destructive"]')
    # Кнопки в шапке карточки рабочего пространства (видны только для владельца пространства)
    RENAME_WORKSPACE_BUTTON = (By.XPATH, './/button[@aria-label="Переименовать рабочее пространство"]')
    DELETE_WORKSPACE_BUTTON = (By.XPATH, './/button[@aria-label="Удалить рабочее пространство"]')

    @staticmethod
    def workspace_card_by_title(title):
        """Карточка рабочего пространства по заголовку на главной странице."""
        # В названии могут встречаться кавычки — экранируем их через concat(), чтобы не сломать XPath
        if '"' in title:
            segments = title.split('"')
            name_expr = 'concat(' + ", '\"', ".join(f"'{segment}'" for segment in segments) + ')'
        else:
            name_expr = f"'{title}'"
        return (By.XPATH,
                f'//section[starts-with(@id, "workspace-")][.//h2[normalize-space(.)={name_expr}]]')
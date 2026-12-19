from selenium.webdriver.common.by import By


class BoardLocators:
    # Локаторы нового фронта (app.pulsewave.ru), страница доски и задачи

    # Ссылка открытия доски на странице рабочих пространств
    # (div role="link" с aria-label «Открыть доску «Название»»)
    BOARD_LINK = (By.CSS_SELECTOR, 'div[role="link"][aria-label^="Открыть доску «"]')
    # Ссылка возврата к списку рабочих пространств со страницы доски (в сайдбаре)
    TO_WORKSPACES_BUTTON = (By.CSS_SELECTOR, 'a[aria-label="Рабочие пространства"]')
    # Колонка доски: карточка с кнопкой создания задачи
    COLUMNS = (By.CSS_SELECTOR,
               'div[data-slot="card"]:has(button[aria-label="Создать задачу в конце колонки"])')
    # Заголовок колонки
    COLUMN_TITLES = (By.CSS_SELECTOR,
                     'div[data-slot="card"]:has(button[aria-label="Создать задачу в конце колонки"]) '
                     'h3[data-slot="card-title"]')
    # Кнопка создания задачи в конце колонки
    CREATE_TASK_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Создать задачу в конце колонки"]')
    # Кнопка «Создать» в инлайн-форме создания задачи (запасной способ отправки)
    CREATE_SUBMIT_BUTTON = (By.XPATH, '//article[@data-board-task-card]//button[@aria-label="Создать"]')
    # Поле названия задачи (TipTap contenteditable): инлайн-форма создания и заголовок в представлении задачи
    TASK_NAME_FIELD = (By.CSS_SELECTOR, 'div[contenteditable="true"][aria-label="Название задачи"]')
    # Карточка задачи на доске
    TASK_CARDS = (By.CSS_SELECTOR, 'article[data-board-task-card]')
    # Кнопка ключа задачи внутри карточки на доске
    TASK_CARD_KEY = (By.CSS_SELECTOR, 'button[aria-label^="Ключ:"]')
    # Кнопка меню «Действия с задачей» в представлении задачи
    TASK_ACTIONS_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Действия с задачей"]')
    # Ключ задачи в представлении задачи
    TASK_KEY = (By.CSS_SELECTOR, '[aria-label^="Ключ задачи:"]')
    # Пункт меню «Удалить» в меню действий задачи
    DELETE_MENU_ITEM = (By.XPATH, '//*[@role="menuitem"][normalize-space(.)="Удалить"]')
    # Диалог подтверждения удаления задачи
    DELETE_DIALOG = (By.CSS_SELECTOR, '[data-slot="dialog-content"]')
    DELETE_DIALOG_TITLE = (By.CSS_SELECTOR, '[data-slot="dialog-title"]')
    DELETE_DIALOG_DESC = (By.XPATH, '//div[@data-slot="dialog-content"]//p')
    DELETE_DIALOG_CONFIRM = (By.XPATH, '//div[@data-slot="dialog-content"]//button[normalize-space(.)="Удалить"]')
    # Ссылка возврата на доску из представления задачи (без указания тега: компонент рендерится как <a>)
    BACK_TO_BOARD_LINK = (By.CSS_SELECTOR, '[aria-label^="Назад на доску"]')

    @staticmethod
    def board_link_by_name(name):
        return (By.CSS_SELECTOR, f'div[role="link"][aria-label="Открыть доску «{name}»"]')

    @staticmethod
    def task_card_by_name(name):
        # Исключаем инлайн-форму создания задачи: она тоже рендерится как article[data-board-task-card],
        # но содержит contenteditable-поле названия
        return (By.XPATH,
                f'//article[@data-board-task-card][not(.//div[@contenteditable="true"])]'
                f'[.//p[normalize-space()="{name}"]]')
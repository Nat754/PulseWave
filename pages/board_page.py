import time

import allure
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from locators.board_locators import BoardLocators
from pages.base_page import BasePage


class BoardPage(BasePage):
    locator = BoardLocators()

    # ---------- Пространство -> Доска ----------

    @allure.step("Открыть первую доступную доску на странице рабочих пространств")
    def open_first_board(self):
        self.element_is_clickable(self.locator.BOARD_LINK).click()
        return self.board_is_loaded()

    @allure.step("Открыть доску по названию на странице рабочих пространств")
    def open_board_by_name(self, name):
        self.element_is_clickable(self.locator.board_link_by_name(name)).click()
        return self.board_is_loaded()

    @allure.step("Дождаться загрузки доски (отображены колонки)")
    def board_is_loaded(self):
        return self.elements_are_visible(self.locator.COLUMNS)

    @allure.step("Получить названия колонок на доске")
    def get_column_titles(self):
        return [column.text for column in self.elements_are_visible(self.locator.COLUMN_TITLES)]

    @allure.step("Вернуться к списку рабочих пространств")
    def go_to_workspaces(self):
        self.element_is_clickable(self.locator.TO_WORKSPACES_BUTTON).click()

    # ---------- Задача ----------

    @allure.step("Создать задачу в выбранной колонке")
    def create_task(self, name, column_index=0):
        create_buttons = self.elements_are_visible(self.locator.CREATE_TASK_BUTTON)
        create_buttons[column_index].click()
        field = self.element_is_visible(self.locator.TASK_NAME_FIELD)
        field.click()
        field.send_keys(name)
        field.send_keys(Keys.ENTER)
        if not self._creation_form_is_closed():
            # Enter не сработал (форма ещё анимировалась) — создаём задачу кнопкой «Создать»
            self.element_is_clickable(self.locator.CREATE_SUBMIT_BUTTON).click()
        self._wait_creation_form_closed()
        return self.get_task_card(name)

    def _creation_form_is_closed(self):
        old_timeout = self.timeout
        self.timeout = 3
        try:
            self.element_is_not_visible(self.locator.TASK_NAME_FIELD)
            return True
        except TimeoutException:
            return False
        finally:
            self.timeout = old_timeout

    def _wait_creation_form_closed(self):
        old_timeout = self.timeout
        self.timeout = 15
        try:
            self.element_is_not_visible(self.locator.TASK_NAME_FIELD)
        finally:
            self.timeout = old_timeout

    # Список карточек внутри колонки доски виртуализован: карточки вне зоны рендера
    # не попадают в DOM. Скроллируемый контейнер ищем среди потомков колонки.
    _COLUMN_CARD_LISTS_JS = """
        const lists = [];
        for (const col of document.querySelectorAll(
                'div[data-slot="card"]:has(button[aria-label="Создать задачу в конце колонки"])')) {
            const list = [...col.querySelectorAll('*')]
                .find(el => el.scrollHeight > el.clientHeight + 10);
            if (list) lists.push(list);
        }
        return lists;
    """

    def _column_card_lists(self):
        """Скроллируемые контейнеры со списком карточек каждой колонки доски."""
        return self.driver.execute_script(self._COLUMN_CARD_LISTS_JS)

    def _reset_columns_scroll(self):
        for el in self._column_card_lists():
            self.driver.execute_script('arguments[0].scrollTop = 0;', el)

    def _scroll_columns_step(self, step=400):
        """Прокрутить списки карточек всех колонок на step пикселей.

        Возвращает True, если хоть один список ещё можно прокрутить дальше.
        """
        moved = False
        for el in self._column_card_lists():
            moved |= self.driver.execute_script(
                'arguments[0].scrollTop += arguments[1];'
                'return arguments[0].scrollTop < arguments[0].scrollHeight - arguments[0].clientHeight;',
                el, step)
        return moved

    def _wait_card(self, locator, timeout):
        """Дождаться карточки в течение timeout секунд; вернуть None, если не появилась."""
        old_timeout = self.timeout
        self.timeout = timeout
        try:
            return self.element_is_visible(locator)
        except TimeoutException:
            return None
        finally:
            self.timeout = old_timeout

    @allure.step("Получить карточку задачи по названию на доске")
    def get_task_card(self, name):
        locator = self.locator.task_card_by_name(name)
        card = self._wait_card(locator, 10)
        if card:
            return card
        # Карточки нет в DOM: скорее всего, список карточек колонки виртуализован
        # и карточка вне зоны рендера. Прокручиваем списки карточек колонок
        # сверху вниз, пока карточка не попадёт в зону рендера.
        self._reset_columns_scroll()
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if not self._scroll_columns_step():
                break
            card = self._wait_card(locator, 1)
            if card:
                return card
        # Карточки нет ни в зоне рендера, ни после прокрутки всех колонок
        return self.element_is_visible(locator)

    @allure.step("Проверить отсутствие карточки задачи по названию на доске")
    def task_card_is_not_present(self, name):
        # Виртуализация списка карточек: отсутствие карточки в DOM не означает
        # отсутствие задачи на доске — сначала прокручиваем списки карточек колонок.
        self._reset_columns_scroll()
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline and self._scroll_columns_step():
            pass
        old_timeout = self.timeout
        self.timeout = 5
        try:
            self.elements_are_present(self.locator.task_card_by_name(name))
            return False
        except TimeoutException:
            return True
        finally:
            self.timeout = old_timeout

    @allure.step("Получить ключ карточки задачи по названию")
    def get_task_card_key(self, name):
        # Ключ появляется на карточке с задержкой (после ответа сервера) — опрашиваем до 15 секунд
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            try:
                card = self.get_task_card(name)
                keys = card.find_elements(*self.locator.TASK_CARD_KEY)
                if keys:
                    return keys[0].text
            except Exception:
                pass
            time.sleep(1)
        return ''

    @allure.step("Открыть задачу по названию")
    def open_task(self, name):
        # Кликаем по названию задачи в карточке: клик по другим зонам карточки
        # (срок, ответственные) может не открывать задачу
        card = self.get_task_card(name)
        card.find_element(By.TAG_NAME, 'p').click()
        # Дождаться загрузки представления задачи
        self.element_is_visible(self.locator.TASK_NAME_FIELD)
        return self

    @allure.step("Получить название открытой задачи")
    def get_task_title(self):
        return self.element_is_visible(self.locator.TASK_NAME_FIELD).text

    @allure.step("Получить ключ открытой задачи")
    def get_task_key(self):
        return self.element_is_visible(self.locator.TASK_KEY).text

    # Выделить всё содержимое contenteditable-поля через DOM Range
    _SELECT_ALL_JS = """
        const el = arguments[0];
        const range = document.createRange();
        range.selectNodeContents(el);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
    """

    @allure.step("Переименовать открытую задачу")
    def rename_task(self, new_name):
        # Cmd/Ctrl+A в TipTap срабатывает нестабильно — выделяем текст через DOM Range
        # и повторяем попытку, если название не изменилось
        for _ in range(3):
            title = self.element_is_visible(self.locator.TASK_NAME_FIELD)
            title.click()
            self.driver.execute_script(self._SELECT_ALL_JS, title)
            title.send_keys(new_name)
            title.send_keys(Keys.ENTER)
            current = self.get_task_title()
            if current == new_name:
                return current
        return self.get_task_title()

    @allure.step("Удалить открытую задачу")
    def delete_task(self):
        # Кнопка меню может быть перекрыта — кликаем через JS
        self.find_element_and_click(self.locator.TASK_ACTIONS_BUTTON)
        self.element_is_clickable(self.locator.DELETE_MENU_ITEM).click()
        self.element_is_visible(self.locator.DELETE_DIALOG)
        self.element_is_clickable(self.locator.DELETE_DIALOG_CONFIRM).click()
        # После удаления приложение возвращает на доску
        return self.board_is_loaded()

    @allure.step("Вернуться на доску из представления задачи")
    def go_back_to_board(self):
        self.element_is_clickable(self.locator.BACK_TO_BOARD_LINK).click()
        return self.board_is_loaded()
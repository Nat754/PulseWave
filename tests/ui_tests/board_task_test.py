import time

import allure
import pytest

from pages.workspace_page import WorkspacePage
from tests.constant import BoardConstant, Links


@pytest.mark.smoke
@allure.epic("Основной функционал: Пространство — Доска — Задача")
class TestWorkspaceBoardTask:
    boardconst = BoardConstant()

    @staticmethod
    def unique_task_name():
        """Уникальное название задачи, чтобы карточки тестов не пересекались."""
        return f'{BoardConstant.TASK_NAME_PREFIX} {int(time.time())}'

    @pytest.fixture()
    def task(self, board_open):
        """Создать задачу с уникальным названием; после теста удалить её.

        Имя задачи хранится в словаре, чтобы тест мог обновить его (например, после переименования),
        и очистка удалила задачу по актуальному названию.
        """
        name = self.unique_task_name()
        with allure.step(f'Создать задачу «{name}» на доске'):
            board_open.create_task(name)
        task = {'name': name}
        yield board_open, task
        with allure.step('Удалить тестовую задачу'):
            try:
                if not board_open.task_card_is_not_present(task['name']):
                    board_open.open_task(task['name'])
                    board_open.delete_task()
            except Exception:
                pass

    @allure.title("BT.1 Проверка открытия доски из рабочего пространства")
    def test_open_board_from_workspace(self, board_open, driver):
        with allure.step('Проверить переход на страницу доски'):
            url = driver.current_url
            assert '/board/' in url, f'Не выполнен переход на страницу доски, текущий URL: {url}'

    @allure.title("BT.2 Проверка отображения колонок на доске")
    def test_board_columns_are_visible(self, board_open):
        with allure.step('Проверить видимость колонок доски'):
            columns = board_open.board_is_loaded()
            assert columns, 'На доске нет ни одной колонки'
        with allure.step('Проверить названия колонок'):
            titles = board_open.get_column_titles()
            assert all(title.strip() for title in titles), 'У какой-то колонки пустое название'

    @allure.title("BT.3 Проверка создания задачи на доске")
    def test_create_task(self, board_open):
        name = self.unique_task_name()
        with allure.step(f'Создать задачу «{name}» в первой колонке'):
            board_open.create_task(name)
        with allure.step('Проверить появление карточки задачи на доске'):
            card = board_open.get_task_card(name)
            assert card, f'Карточка задачи «{name}» не появилась на доске'
        with allure.step('Проверить наличие ключа задачи'):
            key = board_open.get_task_card_key(name)
            assert key.startswith('#'), f'Некорректный ключ задачи: {key}'
        with allure.step('Удалить созданную задачу'):
            board_open.open_task(name)
            board_open.delete_task()

    @allure.title("BT.4 Проверка открытия задачи и её названия")
    def test_open_task(self, task):
        page, task_data = task
        with allure.step('Открыть задачу'):
            page.open_task(task_data['name'])
        with allure.step('Проверить переход в представление задачи'):
            assert '/task/' in page.driver.current_url, 'Не выполнен переход в представление задачи'
        with allure.step('Проверить название задачи'):
            title = page.get_task_title()
            assert title == task_data['name'], f"ОР: {task_data['name']}, ФР: {title}"
        with allure.step('Проверить ключ задачи'):
            key = page.get_task_key()
            assert '#' in key, f'Некорректный ключ задачи: {key}'

    @allure.title("BT.5 Проверка переименования задачи")
    def test_rename_task(self, task):
        page, task_data = task
        new_name = self.unique_task_name()
        with allure.step('Открыть задачу'):
            page.open_task(task_data['name'])
        with allure.step(f'Переименовать задачу в «{new_name}»'):
            title = page.rename_task(new_name)
            assert title == new_name, f'ОР: {new_name}, ФР: {title}'
        task_data['name'] = new_name
        with allure.step('Вернуться на доску'):
            page.go_back_to_board()
        with allure.step('Проверить карточку задачи с новым названием'):
            card = page.get_task_card(new_name)
            assert card, f'Карточка задачи «{new_name}» не найдена на доске после переименования'

    @allure.title("BT.6 Проверка удаления задачи")
    def test_delete_task(self, task):
        page, task_data = task
        with allure.step('Открыть задачу'):
            page.open_task(task_data['name'])
        with allure.step('Удалить задачу через меню «Действия с задачей»'):
            page.delete_task()
        with allure.step('Проверить возврат на доску'):
            assert '/board/' in page.driver.current_url, 'После удаления задачи не выполнен возврат на доску'
        with allure.step('Проверить отсутствие карточки задачи'):
            assert page.task_card_is_not_present(task_data['name']), \
                f'Задача «{task_data["name"]}» не удалилась с доски'

    @allure.title("BT.7 Проверка возврата к рабочим пространствам со страницы доски")
    def test_back_to_workspaces(self, board_open, driver):
        with allure.step('Вернуться к списку рабочих пространств'):
            board_open.go_to_workspaces()
        with allure.step('Проверить отображение страницы рабочих пространств'):
            page = WorkspacePage(driver)
            assert page.get_workspace_cards(), 'Не отобразились карточки рабочих пространств'
            assert driver.current_url == Links.WORKSPACE, \
                f'ОР: {Links.WORKSPACE}, ФР: {driver.current_url}'
import datetime
from data import email1


class Links:
    START_PAGE = 'https://pulsewave.ru/'
    # START_PAGE = 'https://web.dev.pulsewave.ru/'
    # START_PAGE = 'https://new.front.pulsewave.ru/'
    MAIN_PAGE = 'https://app.pulsewave.ru/' if START_PAGE == 'https://pulsewave.ru/' \
        else 'https://app.dev.pulsewave.ru/'
    BASE_URL = 'https://api.pulsewave.ru/api/v3/'
    MAIN_PAGE_HOME = f'{START_PAGE}home'
    LOGIN_PAGE = f'{MAIN_PAGE}auth/login'
    SIGNUP_PAGE = f'{MAIN_PAGE}auth/signup'
    TERMS = f'{START_PAGE}terms/'
    # Новый фронт: рабочее пространство открывается по корневому URL приложения
    WORKSPACE = MAIN_PAGE
    PRIVACY = f'{START_PAGE}privacy/'
    PASSWORD_RECOVERY = f'{MAIN_PAGE}auth/password/reset'
    MAIL_URL = 'https://mail.ru/'
    LI_URL = 'https://www.linkedin.com/company/pulsewave-team'
    AVAILABILITY_URLS = [
        'https://web.dev.pulsewave.ru/',
        'https://app.dev.pulsewave.ru/',
        'https://api.dev.pulsewave.ru/docs/',
        'https://pulsewave.ru/',
        'https://app.pulsewave.ru/'
    ]


class Messages:
    WRONG_PASSWORD_MSG = 'Некорректный e-mail или пароль'
    FORGOT_PASSWORD_MSG = 'Забыли пароль?'
    PASSWORD_RULES_MSG = 'Слабый пароль. Пароль должен содержать минимум 8 символов, включая буквы и цифры'
    # Новый фронт: текст чекбокса с точкой на конце
    PULSEWAVE_POLICY_MSG = 'Я согласен получать новости и обновления PulseWave.'
    # Новый фронт: короткий текст чекбокса согласия с условиями
    PULSEWAVE_TERMS_MSG = ('Я согласен с Политикой конфиденциальности '
                           'и Пользовательским соглашением')
    AGREEMENT_MSG = 'Регистрируясь, я соглашаюсь с Условиями пользования и Политикой конфиденциальности'
    INVALID_PASSWORD_MSG = ('Слабый пароль. Пароль должен содержать минимум 8 символов, включая буквы и '
                            'цифры')
    INVALID_EMAIL_MSG = 'Пожалуйста, введите корректную почту.'
    # Новый фронт: сообщение под полем без части "Повторите попытку, пожалуйста"
    PASSWORDS_NOT_EQUAL_MSG = 'Пароли не совпадают'
    EMAIL_WAS_SEND = 'На Ваш электронный адрес'
    GO_TO_EMAIL = ('выслана ссылка для восстановления пароля. '
                   'Пожалуйста, пройдите по ней и создайте новый пароль для учётной записи.')
    # Новый фронт: на уже зарегистрированный емайл возвращается общая ошибка
    EXISTING_EMAIL = 'Данный электронный адрес уже зарегистрирован'
    NON_EXISTENT_EMAIL = 'Данный электронный адрес не найден'
    # Новый фронт: диалог подтверждения выхода из аккаунта
    EXIT_CONFIRM_TITLE = 'Выйти из аккаунта?'
    EXIT_CONFIRM_DESC = 'Текущая сессия будет завершена. Для входа потребуется снова указать пароль.'
    # Новый фронт: ссылка возврата к пространствам на странице настроек называется 'Рабочие пространства'
    TO_MAIN_TEXT = 'Рабочие пространства'
    TITLE_ERROR = 'Ошибка'
    OLD_LINK = 'Эта ссылка устарела.\nВы будете перенаправлены на страницу авторизации.'
    RESEND_MSG = 'Повторную отправку можно сделать не чаще раза в сутки'


class TestData:
    WEAK_PASSWORD = ['1ё3', 'qwertyui', '12345678']
    SET_OF_BROWSERS = ['chrome']
    PAGES_ALL = [Links.START_PAGE, Links.LOGIN_PAGE, Links.SIGNUP_PAGE, Links.PASSWORD_RECOVERY]
    PAGES_APP = [Links.LOGIN_PAGE, Links.SIGNUP_PAGE, Links.PASSWORD_RECOVERY]


class FooterConstant:
    COOKIES = f'{Links.MAIN_PAGE}documents/cookies'
    LICENSE_TITLE = 'ЛИЦЕНЗИОННЫЙ ДОГОВОР (ОФЕРТА)'
    LICENSE_LINK = 'Условия пользования'
    TERMS = 'Пользовательское соглашение'
    PRIVACY = 'Политика конфиденциальности'
    YEAR_COOPERATION = datetime.datetime.now().year
    TEXT_COOPERATION = f'© PulseWave, 2023-{YEAR_COOPERATION}'
    EMAIL_TEXT = 'info@pulsewave.ru'
    EMAIL_TEXT_HOVER = 'mailto:info@pulsewave.ru'
    COOKIES_TEXT = ('Мы используем cookie-файлы, чтобы было удобно пользоваться сайтом. Продолжая '
                    'пользоваться сайтом, вы соглашаетесь с использованием cookie-файлов. Вы '
                    'можете запретить их в настройках браузера.')
    COOKIES_BUTTON = 'OK'
    # Значения замерены на лендинге (pulsewave.ru)
    CHECK_TEXT = [
        ('font-size', '16px', 'размера шрифта'),
        ('color', 'rgba(16, 16, 18, 1)', 'цвета шрифта'),
        ('font-family', 'Mulish, sans-serif', 'шрифта')
    ]
    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma
    CHECK_TEXT_APP = [
        ('font-size', '14px', 'размера шрифта'),
        ('color', 'oklch(0.556 0 0)', 'цвета шрифта'),
        ('font-weight', '400', 'насыщенности шрифта')
    ]
    FOOTER_LIST = ['Пользовательское соглашение', 'Политика конфиденциальности', 'info@pulsewave.ru', f'©PulseWave, 2023-{YEAR_COOPERATION}']
    # Новый фронт: копирайт отличается — с пробелом после © и длинным тире
    FOOTER_LIST_APP = ['Пользовательское соглашение', 'Политика конфиденциальности', 'info@pulsewave.ru', f'© PulseWave, 2023–{YEAR_COOPERATION}']


class HeaderConstant:
    TEXT_LOGIN = 'Войти'
    TEXT_SIGNUP = 'Регистрация'
    # Значения замерены на старом фронте
    CHECK_BUTTON = [
        ('font-size', '18px', 'размера шрифта'),
        ('color', 'rgba(66, 66, 66, 1)', 'цвета шрифта'),
        ('font-family', 'Mulish, sans-serif', 'шрифта'),
        ('background-color', 'rgba(252, 224, 88, 1)', 'цвета')
    ]
    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma.
    # Фон таба зависит от состояния (активный/неактивный), проверяется отдельно в H.9
    CHECK_BUTTON_APP = [
        ('font-size', '14px', 'размера шрифта'),
        ('color', 'oklch(0.145 0 0)', 'цвета шрифта'),
        ('font-weight', '500', 'насыщенности шрифта')
    ]
    # Новый фронт: активный таб подсвечен белым фоном, неактивный — прозрачный
    TAB_ACTIVE_BG = 'oklch(1 0 0)'
    TAB_INACTIVE_BG = 'rgba(0, 0, 0, 0)'


class LoginConstant:
    LOGIN_PAGE_TITLE = 'Вход'
    TEXT_LOGIN = 'Войти'

    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma
    CHECK_TITLE = [
        ("font-size", '16px', 'размера шрифта'),
        ("color", 'oklch(0.145 0 0)', 'цвета шрифта'),
        ("font-weight", '600', 'насыщенности шрифта')
    ]

    WRONG_PASSWORD_CSS = {
        'color': 'rgba(230, 0, 0, 1)',
        'font-size': '13px',
        'font-weight': '400'
    }

    FORGOT_PASSWORD_CSS = {
        'color': 'oklch(0.556 0 0)',
        'font-size': '12px',
        'font-weight': '400'
    }


class WorkspaceConstant:
    WORKSPACE_TITLE = 'Рабочие пространства'
    # Новый фронт: заголовок страницы во вкладке браузера
    WORKSPACE_PAGE_TITLE = 'Рабочие пространства — PulseWave'
    # Новый фронт: главный заголовок — 'Рабочие пространства' (ранее 'Ваши рабочие пространства')
    MAIN_WORKSPACE_TITLE = 'Рабочие пространства'
    READ_ALL_BUTTON_TEXT = 'Отметить все как прочитанные'
    NOTIFICATIONS_TITLE = 'Уведомления'
    UNREAD_LABEL = 'Непрочитанные'
    # Новый фронт: фон переключателя 'Непрочитанные' (включён/выключен)
    TOGGLE_COLOR = ['oklch(0.905 0.182 98.111)', 'oklch(0.922 0 0)']
    # Новый фронт: пустое состояние списка непрочитанных уведомлений
    NO_NOTIFICATIONS = 'Нет непрочитанных уведомлений'

    # ---------- Создание / переименование / удаление рабочего пространства ----------

    # Префикс названия тестового рабочего пространства; уникальность обеспечивается меткой времени
    TEST_NAME_PREFIX = 'Автотест РП'
    # Заголовки диалогов
    CREATE_DIALOG_TITLE = 'Создать рабочее пространство'
    RENAME_DIALOG_TITLE = 'Переименовать пространство'
    DELETE_DIALOG_TITLE = 'Удалить рабочее пространство?'
    DELETE_DIALOG_DESC_TEMPLATE = '«{name}» будет удалено вместе со связанными данными. Это действие нельзя отменить.'
    # Тексты кнопок форм
    CREATE_SUBMIT_TEXT = 'Создать'
    RENAME_SUBMIT_TEXT = 'Сохранить'
    # Валидация названия рабочего пространства (форма и API)
    NAME_MAX_LENGTH = 50
    NAME_MAX_LENGTH_ERROR = 'Убедитесь, что это значение содержит не более 50 символов.'
    EMPTY_NAME_ERROR = 'Это поле не может быть пустым.'


class BoardConstant:
    # Страница доски и задачи (новый фронт app.pulsewave.ru)

    # Префикс названия тестовой задачи; уникальность обеспечивается меткой времени
    TASK_NAME_PREFIX = 'Автотест задача'
    # Текст диалога подтверждения удаления задачи
    DELETE_DIALOG_TITLE = 'Удалить задачу?'
    DELETE_DIALOG_DESC_TEMPLATE = 'Задача «{name}» будет удалена без возможности восстановления.'


class MainConstant:
    MAIN_PAGE_TITLE = 'PulseWave'
    TEXT_SIGNUP = 'Зарегистрироваться'
    MAIN_TITLE = 'PULSEWAVE'
    USEFUL_INTERFACE = 'Удобный и понятный интерфейс!'
    ALL_TIME = 'Самый высокий уровень бесперебойной работы!'
    FIRST_SAFETY = 'Ваша безопасность и конфиденциальность для нас на первом месте!'
    FULL_FUNCTIONALITY = (f'Неограниченный функционал, понятный интерфейс и большое количество '
                          f'возможностей\nпомогут Вам улучшить рабочий процесс.')
    ONE_APP = 'Одно приложениe для решения всех Ваших задач!'

    CHECK_BUTTON = [
        ('font-size', '18px', 'размера шрифта'),
        ('color', 'rgba(66, 66, 66, 1)', 'цвета шрифта'),
        ('font-family', 'Mulish, sans-serif', 'шрифта'),
        ('background-color', 'rgba(252, 224, 88, 1)', 'цвета')
    ]
    CHECK_TEXT = [
        ('font-size', '16px', 'размера шрифта'),
        ('color', 'rgba(16, 16, 18, 1)', 'цвета шрифта'),
        ('font-family', 'Mulish, sans-serif', 'шрифта')
    ]
    CHECK_TITLE = [
        ('font-size', '80px', 'размера шрифта'),
        ('color', 'rgba(66, 66, 66, 1)', 'цвета шрифта'),
        ('font-family', 'Mulish, sans-serif', 'шрифта')
    ]


class LendingConstant:
    TEXT_LOGIN = 'Войти'
    TEXT_AUTH_FREE = 'Бесплатная регистрация'


class PasswordRecoveryConstant:
    # Новый фронт: заголовок формы — 'Сброс пароля', 'Восстановление пароля' — состояние после отправки письма
    RECOVERY_PAGE_TITLE = 'Сброс пароля'
    SENT_PAGE_TITLE = 'Восстановление пароля'
    CONFIRM_PAGE_TITLE = 'Новый пароль'
    # Новый фронт: кнопка отправки ссылки (на старом фронте — 'Продолжить')
    RESUME_BUTTON_TEXT = 'Отправить ссылку'
    SAVE_PASSWORD_BUTTON_TEXT = 'Сохранить пароль'
    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma
    CHECK_TITLE = [
        ("font-size", '16px', 'размера шрифта'),
        ("color", 'oklch(0.145 0 0)', 'цвета шрифта'),
        ("font-weight", '600', 'насыщенности шрифта')
    ]


class SignUpConstants:
    SIGNUP_PAGE_TITLE = 'Регистрация'
    TEXT_SIGNUP = 'Регистрация'

    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma
    CHECK_TITLE = [
        ("font-size", '16px', 'размера шрифта'),
        ("color", 'oklch(0.145 0 0)', 'цвета шрифта'),
        ("font-weight", '600', 'насыщенности шрифта')
    ]

    # Значения замерены на новом фронте (app.pulsewave.ru); сверить с макетами Figma
    PASSWORD_RULES_CSS = {
        'color': 'oklch(0.577 0.245 27.325)',
        'font-size': '14px',
        'font-weight': '400'
    }

    PULSEWAVE_POLICY_CSS = {
        'color': 'oklch(0.145 0 0)',
        'font-size': '14px',
        'font-weight': '400'
    }

    PULSEWAVE_TERMS_CSS = {
        'color': 'oklch(0.145 0 0)',
        'font-size': '14px',
        'font-weight': '400'
    }

    INCORRECT_EMAIL = ['test@test', 'test.test']
    # WEAK_PASSWORD = ['password', '12345678', '1Passw', '!1Pas  sword', '!1Password  ', '  !1Password']

    # Новый фронт: после отправки формы переход на состояние "Подтверждение регистрации"
    PENDING_TITLE = 'Подтверждение регистрации'
    PENDING_MESSAGE = (f'Мы отправили письмо на {email1}. Перейдите по ссылке в письме, '
                       f'чтобы подтвердить адрес и активировать учётную запись.')
    # Новый фронт: страница "Аккаунт активирован" по ссылке из письма
    SUCCESS_TITLE = 'Аккаунт активирован'
    WELCOME = 'Поздравляем!'
    # Новый фронт: toast об успешном удалении профиля
    DELETE_USER_MSG = 'Профиль удалён'
    DELETE_PROFILE_TITLE = 'Удалить профиль?'

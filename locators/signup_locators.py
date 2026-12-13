from selenium.webdriver.common.by import By


class SignUpLocators:

    TITLE_SIGNUP = (By.CSS_SELECTOR, 'h3[data-slot="card-title"]')
    ALLOW_ALL_COOKIES = (By.CSS_SELECTOR, '[data-slot="alert-dialog-footer"] button')
    EMAIL_FIELD = (By.ID, 'signup-email')
    PASSWORD_FIELD = (By.ID, 'signup-password')
    CONFIRM_PASSWORD_FIELD = (By.ID, 'signup-password-confirm')
    CHECKBOX_TERMS = (By.ID, 'signup-legal')
    CHECKBOX_MARKETING = (By.ID, 'signup-marketing-opt-in')
    TERMS_MESSAGE = (By.CSS_SELECTOR, 'label[for="signup-legal"]')
    POLICY_MESSAGE = (By.CSS_SELECTOR, 'label[for="signup-marketing-opt-in"]')
    POLICY_SERVICE_LINK = (By.CSS_SELECTOR, 'label[for="signup-legal"] a[href*="privacy"]')
    TERMS_OF_SERVICE_LINK = (By.CSS_SELECTOR, 'label[for="signup-legal"] a[href*="terms"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"][form="signup-form"]')
    WELCOME_BUTTON = (By.CSS_SELECTOR, '[data-slot="button"]')
    FIELD_ERROR = (By.CSS_SELECTOR, '[data-slot="field-error"]')
    TOAST = (By.CSS_SELECTOR, '[data-sonner-toast]')

    # Новый фронт: состояние "Подтверждение регистрации" после отправки формы
    PENDING_MESSAGE = (By.CSS_SELECTOR, '#activation-pending-form p')

    # Новый фронт: страница "Аккаунт активирован" по ссылке из письма
    SUCCESS_MESSAGE = (By.XPATH, '//p[contains(text(), "Поздравляем")]')

    # Меню учётной записи в приложении
    AVATAR = (By.CSS_SELECTOR, '[data-slot="avatar-fallback"]')
    ACCOUNT_MENU = (By.CSS_SELECTOR, '[data-slot="dropdown-menu-item"]')
    SETTINGS_MENU_ITEM = (By.CLASS_NAME, 'router-link-active')
    LOGOUT_MENU_ITEM = (By.XPATH, '//div[@role="menuitem"][contains(., "Выйти")]')
    LOGOUT_DIALOG_MESSAGE = (By.CSS_SELECTOR, '[data-slot="alert-dialog-description"]')

    # Настройки профиля: удаление
    SECURITY_TAB = (By.XPATH, '//button[contains(., "Безопасность")]')
    DELETE_PROFILE_BUTTON = (By.CSS_SELECTOR, 'body > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > aside:nth-child(1) > div:nth-child(2) > div:nth-child(1) > nav:nth-child(1) > div:nth-child(3) > button:nth-child(1)')
    DELETE_PROFILE_INPUT = (By.ID, 'delete-profile-confirm')

from selenium.webdriver.common.by import By


class PasswordRecoveryLocators:

    # Старый фронт — структура не менялась
    RECOVERY_TITLE = (By.TAG_NAME, 'h1')
    ALLOW_ALL_COOKIES = (By.CSS_SELECTOR, '.cookies__body .button__small')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"]')
    INPUT_EMAIL = (By.CLASS_NAME, 'input')
    MESSAGE_SENT_EMAIL = (By.CSS_SELECTOR, '.auth p')
    INPUT_PASSWORD = (By.XPATH, '(//input[@type="password"])[1]')
    INPUT_CONFIRM_PASSWORD = (By.XPATH, '(//input[@type="password"])[2]')
    INVALID_EMAIL = (By.CSS_SELECTOR, '.invalid.invalid-form')

    # Новый фронт (app.pulsewave.ru) — карточки shadcn: форма запроса ссылки,
    # состояние "письмо отправлено" и страница "Новый пароль" по ссылке из письма
    RECOVERY_TITLE_APP = (By.CSS_SELECTOR, 'h3[data-slot="card-title"]')
    INPUT_EMAIL_APP = (By.ID, 'password-reset-email')
    SUBMIT_BUTTON_APP = (By.CSS_SELECTOR, 'button[type="submit"][form="password-reset-form"]')
    MESSAGE_SENT_APP = (By.CSS_SELECTOR, '#password-reset-sent-form p')
    FIELD_ERROR_APP = (By.CSS_SELECTOR, '[data-slot="field-error"]')
    INPUT_PASSWORD_APP = (By.ID, 'password-reset-confirm-password')
    INPUT_CONFIRM_PASSWORD_APP = (By.ID, 'password-reset-confirm-password-confirm')
    SUBMIT_CONFIRM_APP = (By.CSS_SELECTOR, 'button[type="submit"][form="password-reset-confirm-form"]')

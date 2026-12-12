from selenium.webdriver.common.by import By


class LoginPageLocators:

    TITLE_LOGIN = (By.CSS_SELECTOR, 'h3[data-slot="card-title"]')
    ALLOW_ALL_COOKIES = (By.CSS_SELECTOR, '[data-slot="alert-dialog-footer"] button')
    EMAIL = (By.ID, 'login-email')
    PASSWORD = (By.ID, 'login-password')
    PASSWORD_TOGGLE = (By.CSS_SELECTOR, 'button[aria-label="Показать пароль"], button[aria-label="Скрыть пароль"]')
    SUBMIT = (By.CSS_SELECTOR, 'button[type="submit"][form="login-form"]')
    ERROR_TOAST = (By.CSS_SELECTOR, '[data-sonner-toast]')
    FORGOT_PASSWORD = (By.CSS_SELECTOR, 'a[href="/auth/password/reset"]')

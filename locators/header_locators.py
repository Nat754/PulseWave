from selenium.webdriver.common.by import By


class HeaderLocators:

    # Старый фронт — структура хедера не менялась
    LOGO = (By.CSS_SELECTOR, '#app > div > header > span')  # (By.CLASS_NAME, 'header__logo')
    AUTH_LOGIN = (By.CLASS_NAME, 'button__small')
    AUTH_SIGNUP = (By.CLASS_NAME, 'button__small')
    START_SIGNUP = (By.XPATH, '//span[text()="Бесплатная регистрация"]')

    # Новый фронт (app.pulsewave.ru) — хедер на React/shadcn:
    # логотип-ссылка на лендинг (открывается в новой вкладке) и табы авторизации вместо кнопок
    LOGO_APP = (By.CSS_SELECTOR, 'header a[aria-label="PulseWave — на главную"]')
    AUTH_LOGIN_APP = (By.XPATH, '//header//button[@role="tab"][text()="Войти"]')
    AUTH_SIGNUP_APP = (By.XPATH, '//header//button[@role="tab"][text()="Регистрация"]')

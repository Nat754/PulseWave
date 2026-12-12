from selenium.webdriver.common.by import By


class FooterLocators:
    # Лендинг (pulsewave.ru) — структура футера не менялась
    LICENSE = (By.XPATH, '(//span[@class="item__text"])[1]')
    EMAIL = (By.XPATH, '(//span[@class="item__text"])[3]')
    COOPERATION = (By.XPATH, '(//span[@class="item__text"])[4]')
    FOOTER = (By.CSS_SELECTOR, 'footer span.item__text')
    ALLOW_ALL_COOKIES = (By.CLASS_NAME, 'btn-cookies')
    COOKIES_TEXT = (By.CSS_SELECTOR, '.cookies p.text')
    LICENSE_TITLE = (By.CLASS_NAME, 'privacy__title')
    COOKIES_LINK = (By.CLASS_NAME, 'cookies__link')

    # Новый фронт (app.pulsewave.ru) — футер и попап cookie на React/shadcn
    FOOTER_APP = (By.CSS_SELECTOR, 'footer[aria-label="Юридическая информация"]')
    FOOTER_ITEMS_APP = (By.CSS_SELECTOR, 'footer[aria-label="Юридическая информация"] a, '
                                         'footer[aria-label="Юридическая информация"] span:not([aria-hidden="true"])')
    EMAIL_APP = (By.CSS_SELECTOR, 'footer[aria-label="Юридическая информация"] a[href^="mailto"]')
    COOPERATION_APP = (By.CSS_SELECTOR, 'footer[aria-label="Юридическая информация"] span:not([aria-hidden="true"])')
    ALLOW_ALL_COOKIES_APP = (By.CSS_SELECTOR, '[data-slot="alert-dialog-footer"] button')
    COOKIES_TEXT_APP = (By.CSS_SELECTOR, '[data-slot="alert-dialog-description"]')

    # Общие для лендинга и нового фронта
    EMAIL_HOVER = (By.CSS_SELECTOR, 'footer a[href^="mailto"]')
    LINKEDIN_BUTTON = (By.CSS_SELECTOR, 'footer a[href*="linkedin"]')

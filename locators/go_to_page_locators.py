from selenium.webdriver.common.by import By


class GoToPageLocators:

    SEARCH_FIELD = By.XPATH, "//textarea[@placeholder='Найдётся всё']"
    YANDEX_BUTTON = By.XPATH, "//img[@src='/assets/ya.svg']"
    SAMOKAT_BUTTON = By.XPATH, "//img[@src='/assets/scooter.svg']"

from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Кнопки
    SECOND_PAGE_BUTTON = By.XPATH, "//button[text()='Далее']"

    ORDER_BUTTON = By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']"
    YES_BUTTON = By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Да']"

    # Поля ввода
    NAME = By.XPATH, "//input[@placeholder='* Имя']"
    SURNAME = By.XPATH, "//input[@placeholder='* Фамилия']"
    ADDRESS = By.XPATH, "//input[@type='text' and @placeholder='* Адрес: куда привезти заказ']"
    METRO_STATION = By.XPATH, "//input[@placeholder='* Станция метро']"
    PHONE = By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"
    STATION = By.XPATH, ".//div[contains(text(), '{}')]"

    WHEN_TO_BRING = By.XPATH, "//input[@placeholder='* Когда привезти самокат']"
    RENTAL_PERIOD = By.XPATH, "//div[text()='* Срок аренды']"
    RENTAL_DAY = By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='{}']"
    COMMENT = By.XPATH, "//input[@placeholder='Комментарий для курьера']"

    # Чек боксы
    COLOR = By.XPATH, "//label[contains(text(), '{}')]"

    # Информационное поле
    ORDER_HAS_BEEN_PLACED = By.XPATH, "//*[contains(text(), 'Заказ оформлен')]"
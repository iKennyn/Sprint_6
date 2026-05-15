from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(driver, self.timeout)

    @allure.step("Переход на страницу")
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step("Поиск элемента на странице")
    def find_element_with_wait(self, locator):
        self.wait.until(
            expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step("Клик по элементу")
    def click_to_element(self, locator):
        self.wait.until(
            expected_conditions.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    def wait_text(self, locator, text):
        self.wait.until_not(
            expected_conditions.text_to_be_present_in_element_value(locator, text))
        self.driver.find_element(*locator).text

    @allure.step("Ввод текст")
    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step("Получение текста")
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def get_search_placeholder(self, locator):
        element = self.find_element_with_wait(locator)
        return element.get_attribute('placeholder')

    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)

        return method, locator

    @allure.step("Переход на другую вкладку")
    def switch_to_another_window(self, url):
        window_list = self.driver.window_handles
        self.driver.switch_to.window(window_list[-1])
        self.wait.until(expected_conditions.url_contains(url))

    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def current_url(self):
        return self.driver.current_url
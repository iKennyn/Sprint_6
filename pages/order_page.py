from selenium.webdriver import Keys

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
import allure


class OrderPage(BasePage):

    @allure.step("Ввод данных на первой странице заказа")
    def set_first_page_info(self, data):
        self.add_text_to_element(OrderPageLocators.NAME, data['name'])
        self.add_text_to_element(OrderPageLocators.SURNAME, data['last_name'])
        self.add_text_to_element(OrderPageLocators.ADDRESS, data['address'])
        self.add_text_to_element(OrderPageLocators.METRO_STATION, data['metro'])
        self.click_to_element(self.format_locators(OrderPageLocators.STATION, data['metro']))
        self.add_text_to_element(OrderPageLocators.PHONE, data['phone_number'])
        self.click_to_element(
            OrderPageLocators.SECOND_PAGE_BUTTON)

    @allure.step("Ввод данных на второй странице заказа")
    def set_second_page_info(self, data):
        self.add_text_to_element(OrderPageLocators.WHEN_TO_BRING, data['date'])
        self.add_text_to_element(OrderPageLocators.WHEN_TO_BRING, Keys.ENTER)
        self.click_to_element(OrderPageLocators.RENTAL_PERIOD)
        self.click_to_element(self.format_locators(OrderPageLocators.RENTAL_DAY, data['rental_period']))
        self.click_to_element(self.format_locators(OrderPageLocators.COLOR, data['color']))
        self.add_text_to_element(OrderPageLocators.COMMENT, data['comment'])

    def set_info(self, data):
        self.set_first_page_info(data)
        self.set_second_page_info(data)
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)
        self.click_to_element(OrderPageLocators.YES_BUTTON)

    @allure.step("Поиск текста успешного оформления заказа")
    def receive_order_text(self):
        return self.get_text_from_element(OrderPageLocators.ORDER_HAS_BEEN_PLACED)

    @allure.step("Поиск номера заказа")
    def get_order_number(self):
        return self.receive_order_text().split(': ')[1].split('.')[0]

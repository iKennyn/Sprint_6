import pytest
import allure

from data import ORDER_DATA_1, ORDER_DATA_2
from locators.main_page_locators import MainPageLocators
from urls import URL_MAIN_PAGE
from pages.order_page import OrderPage


class TestOrderPage:
    @allure.title("Создание заказаç")
    @pytest.mark.parametrize("locator, order_data", [
        (MainPageLocators.ORDER_BUTTON_UP, ORDER_DATA_1),
        (MainPageLocators.ORDER_BUTTON_DOWN, ORDER_DATA_2),
    ])
    def test_create_order(self, driver, locator, order_data):
        order_page = OrderPage(driver)
        order_page.go_to_url(URL_MAIN_PAGE)
        order_page.scroll_to_element(locator)
        order_page.click_to_element(locator)
        order_page.set_info(order_data)
        assert order_page.receive_order_text() == (f"Заказ оформлен\nНомер заказа: {order_page.get_order_number()}."
                                                   f"  Запишите его:\nпригодится, чтобы отслеживать статус")
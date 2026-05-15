import os
import pytest
from selenium import webdriver

from pages.go_to_page import GoToPage
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture(scope='function')
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()
    os.system("pkill -f Firefox")

@pytest.fixture(scope='function')
def main_page(driver):
    page = MainPage(driver)
    page.timeout = 10
    return page

@pytest.fixture(scope='function')
def order_page(driver):
    page = OrderPage(driver)
    page.timeout = 10
    return page

@pytest.fixture(scope='function')
def go_to_page(driver):
    page = GoToPage(driver)
    return page
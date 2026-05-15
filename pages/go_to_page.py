from pages.base_page import BasePage
from locators.go_to_page_locators import GoToPageLocators
import allure


class GoToPage(BasePage):
    @allure.step("Клик на кнопку 'Яндекс'")
    def click_to_button_yandex(self):
        self.click_to_element(GoToPageLocators.YANDEX_BUTTON)

    @allure.step("Поиск текста в поле поиск на странице 'Яндекс'")
    def get_text_from_placeholder_yandex(self):
        return self.get_search_placeholder(GoToPageLocators.SEARCH_FIELD)

    @allure.step("Клик на кнопку 'Самокат'")
    def click_to_button_samokat(self):
        self.click_to_element(GoToPageLocators.SAMOKAT_BUTTON)
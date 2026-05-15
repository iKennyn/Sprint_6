from urls import URL_MAIN_PAGE, URL_YANDEX_PAGE
import allure

class TestGoToPage:
    @allure.title("Проверка перехода на страницу 'Яндекс' по клику на кнопку")
    def test_go_to_page_yandex(self, go_to_page):
        go_to_page.go_to_url(URL_MAIN_PAGE)
        go_to_page.click_to_button_yandex()
        go_to_page.switch_to_another_window(URL_YANDEX_PAGE)
        assert go_to_page.get_text_from_placeholder_yandex() == 'Найдётся всё'

    @allure.title("Проверка перехода на главную страницу, из раздела оформления заказа")
    def test_go_to_page_main(self, go_to_page, main_page):
        go_to_page.go_to_url(URL_MAIN_PAGE)
        main_page.click_to_order_button()
        go_to_page.click_to_button_samokat()
        assert main_page.search_for_header() == ("Самокат\nна пару дней\nПривезём его прямо к вашей двери,"
                                                 "\nа когда накатаетесь — заберём")

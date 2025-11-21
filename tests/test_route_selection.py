import pytest
import allure
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage


class TestRouteSelection:

    @allure.title("Отображение блока маршрута при вводе двух разных адресов")
    def test_different_addresses_shows_route_selection(self, driver):
            main_page = MainPage(driver)
            main_page.open()
        
            main_page.enter_addresses(
                MainPage.ADDRESS_1,  # Хамовнический вал, 34
                MainPage.ADDRESS_2   # Зубовский бульвар, 37
            )
        
            route_selection = RouteSelectionPage(driver)
            assert route_selection.is_route_selection_block_visible(), \
                "Блок выбора маршрута должен быть видим при вводе двух разных адресов"
    
    @allure.title("При вводе одинакового адреса отображается блок с текстом 'Авто Бесплатно В пути 0 мин.'")
    def test_same_address_shows_free_route(self, driver):
            main_page = MainPage(driver)
            main_page.open()

            main_page.enter_from_address(MainPage.ADDRESS_1)  # Хамовнический вал, 34
            main_page.enter_to_address(MainPage.ADDRESS_1)    # Хамовнический вал, 34

            route_selection = RouteSelectionPage(driver)
            assert route_selection.is_route_selection_block_visible(), \
                "Блок выбора маршрута должен быть видим"

            assert route_selection.is_free_route_text_visible(), \
                "Должен отображаться текст 'Авто Бесплатно В пути 0 мин.'"

import allure

from configs.urls import Urls
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.route_selection_page_locators import RouteSelectionPageLocators
from data import ADDRESS_1 as DATA_ADDRESS_1, ADDRESS_2 as DATA_ADDRESS_2


class MainPage(BasePage):

    # Предустановленные адреса
    ADDRESS_1 = DATA_ADDRESS_1
    ADDRESS_2 = DATA_ADDRESS_2
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = Urls.BASE_PAGE_URL

    @allure.step("Открыть главную страницу")
    def open(self):
        self.navigate_to(self.base_url)
        self.wait_for_page_load()

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self):
        self.wait_for_element_visible(MainPageLocators.FROM_FIELD)

    @allure.step("Ввести адрес в поле 'Откуда'")
    def enter_from_address(self, address):
        from_field = self.find_elements_direct(MainPageLocators.FROM_FIELD_INPUT)

        from_field.clear()
        from_field.send_keys(address)

    @allure.step("Ввести адрес в поле 'Куда")
    def enter_to_address(self, address):
        to_field = self.find_elements_direct(MainPageLocators.TO_FIELD_INPUT)

        to_field.clear()
        to_field.send_keys(address)

    @allure.step("Ввести оба адреса")
    def enter_addresses(self, from_address, to_address):
        self.enter_from_address(from_address)
        self.enter_to_address(to_address)
        self.wait_for_element_visible(RouteSelectionPageLocators.ROUTE_SELECTION_BLOCK)

    @allure.step("Получить количество маркеров на карте")
    def get_map_markers_count(self):
        self.find_elements(MainPageLocators.MARKER_POINT)
        markers = self.find_elements_direct(MainPageLocators.MARKER_POINT)
        return len(markers)

    @allure.step("Проверить видимость карты")
    def is_map_visible(self):
        return self.is_element_visible(MainPageLocators.MAP_CONTAINER)

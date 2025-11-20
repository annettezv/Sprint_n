import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.route_selection_page_locators import RouteSelectionPageLocators
import time


class RouteSelectionPage(BasePage):

    @allure.step("Выбранный маршрут отображается")
    def is_route_selection_block_visible(self):
        return self.is_element_visible(RouteSelectionPageLocators.ROUTE_SELECTION_BLOCK)

    @allure.step("Отображается текст, что стоимость маршрута бесплатная")
    def is_free_route_text_visible(self):
        return self.is_element_visible(RouteSelectionPageLocators.FREE_ROUTE_TEXT)

    @allure.step("Выбрать оптимальный маршрут")
    def click_optimal_route(self):
        self.click(RouteSelectionPageLocators.OPTIMAL_ROUTE_TAB)

    @allure.step("Выбрать быстрый маршрут")
    def click_fast_route(self):
        self.click(RouteSelectionPageLocators.FAST_ROUTE_TAB)

    @allure.step("Выбрать свой маршрут")
    def click_custom_route(self):
        self.click(RouteSelectionPageLocators.CUSTOM_ROUTE_TAB)

    @allure.step("Проверить что таб активен")
    def get_active_tab_text(self):
        active_tab = self.find_element(RouteSelectionPageLocators.ACTIVE_TAB)
        return active_tab.text

    @allure.step("Получить время маршрута")
    def get_route_time(self):
        try:
            time_elements = self.find_elements(RouteSelectionPageLocators.ROUTE_TIME)
            if time_elements:
                return time_elements[0].text
        except:
            pass
        return None

    @allure.step("Получить стоимость маршрута")
    def get_route_cost(self):
        try:
            cost_elements = self.find_elements(RouteSelectionPageLocators.ROUTE_COST)
            if cost_elements:
                return cost_elements[0].text
        except:
            pass
        return None

    @allure.step("Проверить отображение достпуных транспортов")
    def is_transport_types_visible(self):
        try:
            transport_types = [
                RouteSelectionPageLocators.TRANSPORT_CAR, RouteSelectionPageLocators.TRANSPORT_WALK, RouteSelectionPageLocators.TRANSPORT_TAXI,
                RouteSelectionPageLocators.TRANSPORT_BIKE, RouteSelectionPageLocators.TRANSPORT_SCOOTER, RouteSelectionPageLocators.TRANSPORT_DRIVE
            ]
            for transport_type in transport_types:
                if self.is_element_visible(transport_type):
                    return True
            return False
        except:
            return False

    @allure.step("Выбрать драйв")
    def click_transport_drive(self):
        self.click(RouteSelectionPageLocators.TRANSPORT_DRIVE)

    @allure.step("Проверить, что кнопка вызова такси отображается")
    def is_call_taxi_button_visible(self):
        return self.is_element_visible(RouteSelectionPageLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверить, что кнопка вызова такси кликабельна")
    def is_call_taxi_button_enabled(self):
        try:
            button = self.find_element(RouteSelectionPageLocators.CALL_TAXI_BUTTON)
            return button.is_enabled() and button.is_displayed()
        except:
            return False

    @allure.step("Кликнуть на кнопку вызова такси")
    def click_call_taxi_button(self):
        self.click(RouteSelectionPageLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверить, что кнопка вызова такси отображается")
    def is_book_button_visible(self):
        return self.is_element_visible(RouteSelectionPageLocators.BOOK_BUTTON)

    @allure.step("Проверить, что кнопка вызова такси кликабельна")
    def is_book_button_enabled(self):
        try:
            button = self.find_element(RouteSelectionPageLocators.BOOK_BUTTON)
            return button.is_enabled() and button.is_displayed()
        except:
            return False

    @allure.step("Кликнуть кнопку вызова такси")
    def click_book_button(self):
        self.click(RouteSelectionPageLocators.BOOK_BUTTON)

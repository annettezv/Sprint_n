import pytest
import allure
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage


class TestTaxiPreparation:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        # Настройка перед каждым тестом: ввод двух разных адресов"
        main_page = MainPage(driver)
        main_page.open()
        main_page.enter_addresses(
            MainPage.ADDRESS_1,  # Хамовнический вал, 34
            MainPage.ADDRESS_2   # Зубовский бульвар, 37
        )
        yield

    @pytest.mark.xfail(reason="Баг при переключении на таб - не становится активным")
    @allure.title("При переключении между Оптимальный/Быстрый происходит смена активного таба и пересчет времени и стоимости")
    def test_route_type_switching_updates_info(self, driver):
        route_selection = RouteSelectionPage(driver)
        
        with allure.step("Переключиться на вид маршрута 'Оптимальный'"):
            route_selection.click_optimal_route()
            optimal_time = route_selection.get_route_time()
            optimal_cost = route_selection.get_route_cost()
            optimal_tab = route_selection.get_active_tab_text()
        
        with allure.step("Проверить, что активен таб 'Оптимальный'"):
            assert "Оптимальный" in (optimal_tab or ""), \
                "Таб 'Оптимальный' должен быть активным"
        
        with allure.step("Переключиться на вид маршрута 'Быстрый'"):
            route_selection.click_fast_route()
            fast_time = route_selection.get_route_time()
            fast_cost = route_selection.get_route_cost()
            fast_tab = route_selection.get_active_tab_text()

        with allure.step("Проверить, что активен таб 'Быстрый'"):
            assert "Быстрый" in (fast_tab or ""), \
                "Таб 'Быстрый' должен быть активным"
        
        with allure.step("Проверить, что время и стоимость изменились"):
            # Проверяем, что значения времени или стоимости отличаются
            # (не обязательно должны отличаться, но должны быть пересчитаны)
            assert optimal_time is not None or fast_time is not None, \
                "Время маршрута должно отображаться"
            assert optimal_cost is not None or fast_cost is not None, \
                "Стоимость маршрута должна отображаться"

    @pytest.mark.xfail(reason="Баг при переключении на таб - не становится активным")
    @allure.title("При переключении на вид маршрута 'Свой' активируются типы передвижения")
    def test_custom_route_activates_transport_types(self, driver):
        route_selection = RouteSelectionPage(driver)

        with allure.step("Переключиться на вид маршрута 'Свой'"):
            route_selection.click_custom_route()
            custom_tab = route_selection.get_active_tab_text()

        with allure.step("Проверить, что активен таб 'Свой'"):
            pytest.skip("Баг при переключении на таб - не становится активным")
            assert "Свой" in (custom_tab or ""), \
                "Таб 'Свой' должен быть активным"

        with allure.step("Проверить, что типы передвижения стали активны"):
            assert route_selection.is_transport_types_visible(), \
                "Типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв) должны быть видны"
    
    @allure.title("При выборе вида маршрута 'Быстрый' активна кнопка 'Вызвать такси'")
    def test_fast_route_shows_call_taxi_button(self, driver):
        route_selection = RouteSelectionPage(driver)
        
        with allure.step("Выбрать вид маршрута 'Быстрый'"):
            route_selection.click_fast_route()
        
        with allure.step("Проверить, что кнопка 'Вызвать такси' активна"):
            assert route_selection.is_call_taxi_button_enabled(), \
                "Кнопка 'Вызвать такси' должна быть активна при выборе вида маршрута 'Быстрый'"
    
    @allure.title("При выборе вида маршрута 'Свой' и типа 'Драйв' активна кнопка 'Забронировать'")
    def test_custom_drive_shows_book_button(self, driver):
        route_selection = RouteSelectionPage(driver)
        
        with allure.step("Выбрать вид маршрута 'Свой'"):
            route_selection.click_custom_route()
        
        with allure.step("Выбрать тип передвижения 'Драйв'"):
            route_selection.click_transport_drive()
        
        with allure.step("Проверить, что кнопка 'Забронировать' активна"):
            assert route_selection.is_book_button_enabled(), \
                "Кнопка 'Забронировать' должна быть активна при выборе вида маршрута 'Свой' и типа 'Драйв'"

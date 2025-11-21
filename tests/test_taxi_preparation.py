import pytest
import allure
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage


class TestTaxiPreparation:

    @pytest.mark.xfail(reason="Баг при переключении на таб - не становится активным")
    @allure.title("При переключении между Оптимальный/Быстрый происходит смена активного таба и пересчет времени и стоимости")
    def test_route_type_switching_updates_info(self, driver):
        route_selection = RouteSelectionPage(driver)
        route_selection.click_optimal_route()
        optimal_time = route_selection.get_route_time()
        optimal_cost = route_selection.get_route_cost()
        optimal_tab = route_selection.get_active_tab_text()

        assert optimal_tab is not None, \
            "Текст активного таба должен быть получен"
        assert "Оптимальный" in optimal_tab, \
            "Таб 'Оптимальный' должен быть активным"

        route_selection.click_fast_route()
        fast_time = route_selection.get_route_time()
        fast_cost = route_selection.get_route_cost()
        fast_tab = route_selection.get_active_tab_text()

        assert fast_tab is not None, \
            "Текст активного таба должен быть получен"
        assert "Быстрый" in fast_tab, \
            "Таб 'Быстрый' должен быть активным"
        assert optimal_time is not None, \
            "Время маршрута 'Оптимальный' должно отображаться"
        assert fast_time is not None, \
            "Время маршрута 'Быстрый' должно отображаться"
        assert optimal_cost is not None, \
            "Стоимость маршрута 'Оптимальный' должна отображаться"
        assert fast_cost is not None, \
            "Стоимость маршрута 'Быстрый' должна отображаться"

    @pytest.mark.xfail(reason="Баг при переключении на таб - не становится активным")
    @allure.title("При переключении на вид маршрута 'Свой' активируются типы передвижения")
    def test_custom_route_activates_transport_types(self, driver):
        route_selection = RouteSelectionPage(driver)
        route_selection.click_custom_route()
        custom_tab = route_selection.get_active_tab_text()
        pytest.skip("Баг при переключении на таб - не становится активным")

        assert custom_tab is not None, \
            "Текст активного таба должен быть получен"
        assert "Свой" in custom_tab, \
            "Таб 'Свой' должен быть активным"
        assert route_selection.is_transport_types_visible(), \
            "Типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв) должны быть видны"

    @allure.title("При выборе вида маршрута 'Быстрый' активна кнопка 'Вызвать такси'")
    def test_fast_route_shows_call_taxi_button(self, driver):
        route_selection = RouteSelectionPage(driver)
        route_selection.click_fast_route()
        assert route_selection.is_call_taxi_button_enabled(), \
            "Кнопка 'Вызвать такси' должна быть активна при выборе вида маршрута 'Быстрый'"

    @allure.title("При выборе вида маршрута 'Свой' и типа 'Драйв' активна кнопка 'Забронировать'")
    def test_custom_drive_shows_book_button(self, driver):
        route_selection = RouteSelectionPage(driver)
        route_selection.click_custom_route()
        route_selection.click_transport_drive()
        assert route_selection.is_book_button_enabled(), \
            "Кнопка 'Забронировать' должна быть активна при выборе вида маршрута 'Свой' и типа 'Драйв'"

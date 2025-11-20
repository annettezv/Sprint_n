import allure
from pages.main_page import MainPage


class TestRouteDrawing:

    @allure.title("Отрисовка маршрута при вводе двух разных адресов")
    def test_different_addresses_shows_two_points(self, driver):
        # with allure.step("Открыть главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
        
            main_page.enter_addresses(
                MainPage.ADDRESS_1,  # Хамовнический вал, 34
                MainPage.ADDRESS_2   # Зубовский бульвар, 37
            )
        
            assert main_page.is_map_visible(), "Карта должна быть видима"
        
            markers_count = main_page.get_map_markers_count()
            assert markers_count >= 2, f"Ожидалось минимум 2 точки на карте, найдено: {markers_count}"

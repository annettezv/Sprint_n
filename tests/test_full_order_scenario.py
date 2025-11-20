import allure
import pytest
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage
from pages.taxi_order_page import TaxiOrderPage
from pages.waiting_page import WaitingPage


class TestFullOrderScenario:

    @allure.title("Полные сценарий заказа такси с выбором маршрута и сверкой стоимости поездки")
    def test_complete_order_workflow(self, driver, base_url):
        main_page = MainPage(driver)
        route_selection = RouteSelectionPage(driver)
        taxi_order = TaxiOrderPage(driver)
        waiting_page = WaitingPage(driver)
        
        # Открыть главную страницу
        main_page.open()
        
        # Ввести два разных предустановленных адреса
        main_page.enter_addresses(
            MainPage.ADDRESS_1,  # Хамовнический вал, 34
            MainPage.ADDRESS_2   # Зубовский бульвар, 37
        )
        
        # Выбрать вид маршрута 'Быстрый'
        route_selection.click_fast_route()
        
        # Нажать кнопку 'Вызвать такси'
        route_selection.click_call_taxi_button()
        
        # Выбрать тариф 'Рабочий' и сохранить стоимость
        taxi_order.click_tariff_work()
        tariff_cost = taxi_order.get_tariff_price("Рабочий")
        
        # Нажать на галочку "Требования к заказу"
        taxi_order.expand_requirements_on_click()
        
        # Нажать чекбокс "столик для ноутбука"
        taxi_order.check_laptop_table_checkbox()
        
        # Прокрутить страницу вниз
        taxi_order.scroll_down(500)
        
        # Нажать кнопку "ввести номер и заказать"
        taxi_order.click_order_button()
        
        # Проверить отображение уведомления с элементами:
        # - заголовок поиска машины
        # - таймер поиска машины
        # - кнопка отменить
        # - кнопка детали
        assert waiting_page.is_waiting_window_visible(), \
            "Заголовок поиска машины должен быть видимым"
        
        assert waiting_page.is_search_timer_visible(), \
            "Таймер поиска машины должен быть виден"
        
        assert waiting_page.is_cancelling_text_visible(), \
            "Кнопка отмены должна быть видна"
        
        assert waiting_page.is_details_text_visible(), \
            "Кнопка детали должна быть видна"
        
        # Дождаться исчезновения элемента таймера поиска со страницы
        waiting_page.wait_for_timer_disappear()
        
        # Дождаться появления страницы с информацией о водителе
        waiting_page.wait_for_driver_info_page()
        
        # Проверить все элементы новой страницы:
        # - Заголовок: n мин. и приедет >
        # - Номер автомобиля и картинка тарифа в правом верхнем углу
        # - Блок с информацией о водителе: Имя, фото, рейтинг
        # - Кнопки: Отменить, Детали
        assert waiting_page.is_driver_info_page_visible(), \
            "Страница с информацией о водителе должна быть видимой"
        
        # Нажать на кнопку Детали
        waiting_page.click_details_button()
        
        # Сравнить стоимость поездки
        order_cost = waiting_page.get_order_cost_from_details()
        assert order_cost is not None, \
            "Стоимость заказа должна быть указана в деталях"
        
        # Сравниваем стоимости (учитывая возможные различия в формате)
        if tariff_cost:
            assert tariff_cost in order_cost or order_cost in tariff_cost, \
                f"Стоимость в деталях ({order_cost}) должна соответствовать стоимости тарифа ({tariff_cost})"

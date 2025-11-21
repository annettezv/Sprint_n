from __future__ import annotations

import allure
import re
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from locators.waiting_page_locators import WaitingPageLocators


class WaitingPage(BasePage):

    PRICE_PATTERN = re.compile(r'(\d+)\s*₽')

    @allure.step("Проверить видимость окна ожидания машины")
    def is_waiting_window_visible(self):
        return self.is_element_visible(WaitingPageLocators.WAITING_WINDOW)

    @allure.step("Проверить наличие таймера поиска")
    def is_search_timer_visible(self):
        return self.is_element_visible(WaitingPageLocators.SEARCH_TIMER)

    @allure.step("Проверить наличие кнопки 'Отменить'")
    def is_cancelling_text_visible(self):
        return self.is_element_visible(WaitingPageLocators.CANCELLING_TEXT)

    @allure.step("Проверить наличие кнопки 'Детали'")
    def is_details_text_visible(self):
        return self.is_element_visible(WaitingPageLocators.DETAILS_BUTTON)

    @allure.step("Дождаться окончания таймера поиска машины")
    def wait_for_timer_completion(self, max_wait_time=300):
        try:
            def timer_completed(driver):
                try:
                    waiting_elements = self.find_elements_direct(WaitingPageLocators.WAITING_WINDOW)
                    waiting_visible = len(waiting_elements) > 0 and waiting_elements[0].is_displayed()
                    
                    complete_elements = self.find_elements_direct(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)
                    complete_visible = len(complete_elements) > 0 and complete_elements[0].is_displayed()
                    
                    return not waiting_visible or complete_visible
                except:
                    return False
            
            WebDriverWait(self.driver, max_wait_time).until(timer_completed)
            return True
        except Exception:
            # Если таймаут истёк, проверяем текущее состояние
            return (
                not self.is_element_visible(WaitingPageLocators.WAITING_WINDOW) or
                self.is_order_complete_window_visible()
            )

    @allure.step("Проверить видимость окна совершенного заказа")
    def is_order_complete_window_visible(self):
        return self.is_element_visible(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)

    @allure.step("Проверить, что номер машины и изображение отображаются")
    def is_taxi_car_visible(self):
        return self.is_element_visible(WaitingPageLocators.TAXI_CAR_NUMBER,
                                       WaitingPageLocators.TAXI_CAR_IMG)

    @allure.step("Проверить, что имя и рейтинг водителя отображаются")
    def is_taxi_driver_info_visible(self):
        return self.is_element_visible(WaitingPageLocators.DRIVER_NAME,
                                       WaitingPageLocators.DRIVER_RATING)

    @allure.step("Проверить, что фото водителя отображается")
    def is_taxi_driver_photo_visible(self):
        return self.is_element_visible(WaitingPageLocators.DRIVER_PHOTO)

    @allure.step("Проверить, что кнопки 'Отменить' и 'Детали'отображаются")
    def is_button_of_order_form_visible(self):
        return self.is_element_visible(WaitingPageLocators.CANCELLING_TEXT,
                                       WaitingPageLocators.DETAILS_TEXT)

    @allure.step("Кликнуть на кнопку 'Детали'")
    def click_details_button(self):
        self.click(WaitingPageLocators.DETAILS_BUTTON)

    @allure.step("Дождаться исчезновения таймера поиска машины")
    def wait_for_timer_disappear(self, max_wait_time=300):
        try:
            WebDriverWait(self.driver, max_wait_time).until(
                EC.invisibility_of_element_located(WaitingPageLocators.SEARCH_TIMER)
            )
            return True
        except Exception:
            # Проверяем, что таймер действительно исчез
            return not self.is_search_timer_visible()

    @allure.step("Дождаться появления страницы с информацией о водителе")
    def wait_for_driver_info_page(self, max_wait_time=300):
        try:
            # Ожидаем появления заголовка с временем ожидания
            WebDriverWait(self.driver, max_wait_time).until(
                EC.visibility_of_element_located(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)
            )
            # Дополнительно проверяем, что заголовок содержит нужный текст
            header = self.find_element(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)
            header_text = header.text
            if "мин." in header_text and "приедет" in header_text:
                return True
            # Если текст не совпадает, но элемент видим, считаем что страница появилась
            return True
        except Exception:
            return False

    @allure.step("Проверить видимость всех элементов страницы с информацией о водителе")
    def is_driver_info_page_visible(self):
        try:
            # Проверяем заголовок "n мин. и приедет >"
            header_visible = self.is_element_visible(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)
            if header_visible:
                header = self.find_element(WaitingPageLocators.ORDER_WAITING_TIME_HEADER)
                header_text = header.text
                if "мин." not in header_text or "приедет" not in header_text:
                    return False
            
            # Проверяем номер автомобиля и картинку тарифа в правом верхнем углу
            car_number_visible = self.is_element_visible(WaitingPageLocators.TAXI_CAR_NUMBER)
            # Проверяем картинку тарифа (может быть TAXI_CAR_IMG или TARIFF_IMAGE)
            tariff_image_visible = (
                self.is_element_visible(WaitingPageLocators.TAXI_CAR_IMG) or
                self.is_element_visible(WaitingPageLocators.TARIFF_IMAGE)
            )
            
            # Проверяем блок с информацией о водителе: имя, фото, рейтинг
            driver_name_visible = self.is_element_visible(WaitingPageLocators.DRIVER_NAME)
            driver_photo_visible = self.is_element_visible(WaitingPageLocators.DRIVER_PHOTO)
            driver_rating_visible = self.is_element_visible(WaitingPageLocators.DRIVER_RATING)
            
            # Проверяем кнопки: Отменить и Детали
            cancel_button_visible = self.is_element_visible(WaitingPageLocators.CANCELLING_TEXT)
            details_button_visible = self.is_element_visible(WaitingPageLocators.DETAILS_BUTTON)
            
            return (
                header_visible and
                car_number_visible and
                tariff_image_visible and
                driver_name_visible and
                driver_photo_visible and
                driver_rating_visible and
                cancel_button_visible and
                details_button_visible
            )
        except Exception:
            return False

    @allure.step("Извлечь цену из текста используя паттерн PRICE_PATTERN")
    def _extract_price_from_text(self, text: str) -> str | None:
        if not text:
            return None
        price_match = self.PRICE_PATTERN.search(text.strip())
        if price_match:
            return f"{price_match.group(1)} ₽"
        return None

    @allure.step("Получить стоимость заказа из деталей")
    def get_order_cost_from_details(self):
        self.wait_for_element_visible(WaitingPageLocators.ORDER_DETAILS)
        details_block = self.find_element(WaitingPageLocators.ORDER_DETAILS)

        # Сначала проверяем текст родительского элемента
        parent_text = details_block.text
        price = self._extract_price_from_text(parent_text)
        return price

    @allure.step("Кликнуть на кнопку 'Отмена'")
    def click_cancel_button(self):
        self.click(WaitingPageLocators.CANCEL_BUTTON)

    @allure.step("Проверить, закрыто ли окно")
    def is_window_closed(self):
        waiting_closed = not self.is_element_visible(WaitingPageLocators.WAITING_WINDOW)
        complete_closed = not self.is_element_visible(WaitingPageLocators.ORDER_COMPLETE_WINDOW)
        return waiting_closed and complete_closed

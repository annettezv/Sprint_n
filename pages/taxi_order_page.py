import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage
from locators.taxi_order_page_locators import TaxiOrderPageLocators
import time


class TaxiOrderPage(BasePage):

    @allure.step("Проверить видимость формы заказа")
    def is_order_form_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.ORDER_FORM)

    @allure.step("Получить количество всех тарифов")
    def get_all_tariffs_count(self):
        try:
            tariffs = self.find_elements(TaxiOrderPageLocators.ALL_TARIFFS)
            return len(tariffs)
        except:
            # Альтернативный способ - поиск по тексту известных тарифов
            tariff_names = ["Рабочий", "Сонный", "Разговорчивый", "Отпускной", "Глянцевый", "Утешительный"]
            found_count = 0
            for name in tariff_names:
                try:
                    locator = TaxiOrderPageLocators.get_tariff_by_name(name)
                    elements = self.driver.find_elements(*locator)
                    if elements:
                        found_count += 1
                except:
                    pass
            return found_count

    @allure.step("олучить текст активного тарифа")
    def get_active_tariff_text(self):
        try:
            active_tariff = self.find_element(TaxiOrderPageLocators.ACTIVE_TARIFF)
            return active_tariff.text
        except:
            # Альтернативный способ
            try:
                tariffs = self.find_elements(TaxiOrderPageLocators.ALL_TARIFFS)
                for tariff in tariffs:
                    classes = tariff.get_attribute("class") or ""
                    if "active" in classes.lower() or "selected" in classes.lower():
                        return tariff.text
            except:
                pass
            return None

    @allure.step("Выбрать тариф 'Рабочий")
    def click_tariff_work(self):
        self.click(TaxiOrderPageLocators.TARIFF_WORK)

    @allure.step("Выбрать тариф по названию")
    def click_tariff_by_name(self, tariff_name):
        try:
            locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
            tariff_element = self.find_element(locator)
            tariff_element.click()
        except:
            # Альтернативный способ - поиск всех элементов с текстом тарифа
            locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
            tariff_elements = self.driver.find_elements(*locator)
            if tariff_elements:
                # Ищем элемент, который кликабелен (обычно это сам тариф, а не вложенный текст)
                for element in tariff_elements:
                    try:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            return
                    except:
                        continue

    @allure.step("Навести курсор на информационную иконку тарифа")
    def hover_over_tariff_info_icon(self, tariff_name):
        try:
            # Ищем тариф
            tariff_locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
            tariff_element = self.find_element(tariff_locator)
            # Ищем иконку внутри или рядом с тарифом
            try:
                info_icon = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_INFO_ICON_IN_TARIFF)
            except:
                # Если не нашли внутри, ищем рядом
                parent = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_PARENT_ELEMENT)
                info_icon = parent.find_element(*TaxiOrderPageLocators.TARIFF_INFO_ICON_IN_PARENT)
            
            # Наводим курсор
            ActionChains(self.driver).move_to_element(info_icon).perform()
        except:
            # Альтернативный способ - поиск всех иконок
            icons = self.driver.find_elements(*TaxiOrderPageLocators.TARIFF_INFO_ICON)
            if icons:
                ActionChains(self.driver).move_to_element(icons[0]).perform()

    @allure.step("Получить текст всплывающего окна (tooltip)")
    def get_tooltip_text(self):
        try:
            tooltip = self.find_element(TaxiOrderPageLocators.TOOLTIP)
            return tooltip.text
        except:
            return None

    @allure.step("Проверить видимость tooltip")
    def is_tooltip_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.TOOLTIP)

    @allure.step("Проверить наличие поля 'Телефон'")
    def is_phone_field_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.PHONE_FIELD)

    @allure.step("Проверить наличие поля 'Способ оплаты'")
    def is_payment_method_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.PAYMENT_METHOD)

    @allure.step("Проверить наличие поля 'Комментарий водителю'")
    def is_comment_field_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.COMMENT_FIELD)

    @allure.step("Проверить наличие поля 'Требования к заказу'")
    def is_requirements_field_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.REQUIREMENTS_FIELD)

    @allure.step("Раскарыть требования по клику")
    def expand_requirements_on_click(self):
        self.click(TaxiOrderPageLocators.REQUIREMENTS_ARROW)

    @allure.step("Установить чекбокс 'Столик для ноутбука'")
    def check_laptop_table_checkbox(self):
        self.click(TaxiOrderPageLocators.LAPTOP_TABLE_CHECKBOX)

    @allure.step("Кликнуть на кнопку 'Ввести номер и заказать'")
    def click_order_button(self):
        try:
            self.click(TaxiOrderPageLocators.ORDER_BUTTON)
            time.sleep(2)
        except:
            buttons = self.driver.find_elements(*TaxiOrderPageLocators.ORDER_BUTTON_BY_TEXT)
            if buttons:
                buttons[0].click()
                time.sleep(2)

    @allure.step("Получить стоимость тарифа")
    def get_tariff_price(self, tariff_name):
        try:
            tariff_locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
            tariff_element = self.find_element(tariff_locator)
            # Ищем цену рядом с тарифом
            parent = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_PARENT_ELEMENT)
            price_elements = parent.find_elements(*TaxiOrderPageLocators.PRICE_ELEMENTS)
            if price_elements:
                return price_elements[0].text
        except:
            pass
        return None

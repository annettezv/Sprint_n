import allure
from pages.base_page import BasePage
from locators.taxi_order_page_locators import TaxiOrderPageLocators
from locators.waiting_page_locators import WaitingPageLocators


class TaxiOrderPage(BasePage):

    @allure.step("Проверить видимость формы заказа")
    def is_order_form_visible(self):
        return self.is_element_visible(TaxiOrderPageLocators.ORDER_FORM)

    @allure.step("Получить количество всех тарифов")
    def get_all_tariffs_count(self):
        tariffs = self.find_elements(TaxiOrderPageLocators.ALL_TARIFFS)
        return len(tariffs)

    @allure.step("Получить текст активного тарифа")
    def get_active_tariff_text(self):
        active_tariff = self.find_element(TaxiOrderPageLocators.ACTIVE_TARIFF)
        return active_tariff.text

    @allure.step("Выбрать тариф 'Рабочий")
    def click_tariff_work(self):
        self.click(TaxiOrderPageLocators.TARIFF_WORK)

    @allure.step("Выбрать тариф по названию")
    def click_tariff_by_name(self, tariff_name):
        locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
        tariff_element = self.find_element(locator)
        tariff_element.click()

    @allure.step("Навести курсор на информационную иконку тарифа")
    def hover_over_tariff_info_icon(self, tariff_name):

            tariff_locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
            tariff_element = self.find_element(tariff_locator)
            try:
                info_icon = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_INFO_ICON_IN_TARIFF)
            except:
                # Если не нашли внутри, ищем рядом
                parent = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_PARENT_ELEMENT)
                info_icon = parent.find_element(*TaxiOrderPageLocators.TARIFF_INFO_ICON_IN_PARENT)

            # Наводим курсор
            self.hover_over_element(info_icon)


    @allure.step("Получить текст всплывающего окна (tooltip)")
    def get_tooltip_text(self):
        tooltip = self.find_element(TaxiOrderPageLocators.TOOLTIP)
        return tooltip.text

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
        self.click(TaxiOrderPageLocators.ORDER_BUTTON)
        self.wait_for_element_visible(WaitingPageLocators.WAITING_WINDOW)

    @allure.step("Получить стоимость тарифа")
    def get_tariff_price(self, tariff_name):
        tariff_locator = TaxiOrderPageLocators.get_tariff_by_name(tariff_name)
        tariff_element = self.find_element(tariff_locator)
        parent = tariff_element.find_element(*TaxiOrderPageLocators.TARIFF_PARENT_ELEMENT)
        price_elements = parent.find_elements(*TaxiOrderPageLocators.PRICE_ELEMENTS)
        return price_elements[0].text

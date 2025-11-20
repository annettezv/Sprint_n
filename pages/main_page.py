import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from configs.urls import Urls
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_locators import MainPageLocators
from data import ADDRESS_1 as DATA_ADDRESS_1, ADDRESS_2 as DATA_ADDRESS_2
import time


class MainPage(BasePage):
    """Главная страница с полями адресов"""
    
    # Предустановленные адреса
    ADDRESS_1 = DATA_ADDRESS_1
    ADDRESS_2 = DATA_ADDRESS_2
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = Urls.BASE_PAGE_URL

    @allure.step("Открыть главную страницу")
    def open(self):
        """Открыть главную страницу"""
        self.driver.get(self.base_url)
        self.wait_for_page_load()

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self):
        try:
            # Ждём появления хотя бы одного поля ввода
            self.wait_for_element_visible(MainPageLocators.FROM_FIELD)
        except:
            # Если стандартный локатор не работает, ждём любое поле ввода
            WebDriverWait(self.driver, 15).until(
                lambda d: d.find_elements(By.TAG_NAME, "input")
            )

    @allure.step("Ввести адрес в поле 'Откуда'")
    def enter_from_address(self, address):
        try:
            # Попробуем найти поле по различным локаторам
            from_fields = self.driver.find_elements(MainPageLocators.FROM_FIELD_INPUT)
            if not from_fields:
                # Альтернативные локаторы
                from_fields = self.driver.find_elements(MainPageLocators.FROM_FIELD_INPUT_ALT)
                # Обычно первое поле - это "Откуда"
                if from_fields:
                    field = from_fields[0]
                else:
                    field = self.find_element(MainPageLocators.FROM_FIELD)
            else:
                field = from_fields[0]

            field.clear()
            field.send_keys(address)
            time.sleep(1)  # Небольшая задержка для автокомплита

            # Выбрать первый вариант из выпадающего списка
            self.select_first_suggestion()
        except Exception as e:
            # Если не получилось, пробуем через send_keys с Keys
            field = self.find_element(MainPageLocators.FROM_FIELD)
            field.clear()
            field.send_keys(address)
            time.sleep(1)
            field.send_keys(Keys.ARROW_DOWN)
            field.send_keys(Keys.ENTER)

    @allure.step("Ввести адрес в поле 'Куда")
    def enter_to_address(self, address):
        try:
            # Попробуем найти поле по различным локаторам
            to_fields = self.driver.find_elements(MainPageLocators.TO_FIELD_INPUT)
            if not to_fields:
                # Альтернативные локаторы
                all_fields = self.driver.find_elements(MainPageLocators.TO_FIELD_INPUT_ALT)
                # Обычно второе поле - это "Куда"
                if len(all_fields) > 1:
                    field = all_fields[1]
                else:
                    field = self.find_element(MainPageLocators.TO_FIELD)
            else:
                field = to_fields[0]
            
            field.clear()
            field.send_keys(address)
            time.sleep(1)  # Небольшая задержка для автокомплита

            # Выбрать первый вариант из выпадающего списка
            self.select_first_suggestion()
        except Exception as e:
            # Если не получилось, пробуем через send_keys с Keys
            field = self.find_element(MainPageLocators.TO_FIELD)
            field.clear()
            field.send_keys(address)
            time.sleep(1)
            field.send_keys(Keys.ARROW_DOWN)
            field.send_keys(Keys.ENTER)

    @allure.step("Выбрать первый элемент из выпадающего списка предложений")
    def select_first_suggestion(self):
        try:
            # Ждём появления предложений
            suggestions = WebDriverWait(self.driver, 5).until(
                EC.presence_of_all_elements_located(MainPageLocators.SUGGESTION_LIST)
            )
            if suggestions:
                suggestions[0].click()
                time.sleep(1)
        except:
            # Если не получилось найти предложения, используем Enter
            pass

    @allure.step("Ввести оба адреса")
    def enter_addresses(self, from_address, to_address):
        self.enter_from_address(from_address)
        time.sleep(1)
        self.enter_to_address(to_address)
        time.sleep(2)  # Даём время на построение маршрута

    @allure.step("Получить количество маркеров на карте")
    def get_map_markers_count(self):
        try:
            # Ждём появления маркеров
            time.sleep(2)
            markers = self.driver.find_elements(MainPageLocators.MARKER_POINT)
            return len(markers)
        except:
            # Альтернативный способ - проверка через наличие точек на карте
            try:
                map_element = self.find_element(MainPageLocators.MAP_CONTAINER)
                # Ищем все изображения или элементы маркеров внутри карты
                markers = map_element.find_elements(MainPageLocators.MARKER_IMG)
                return len([m for m in markers if m.is_displayed()])
            except:
                return 0

    @allure.step("Проверить видимость карты")
    def is_map_visible(self):
        return self.is_element_visible(MainPageLocators.MAP_CONTAINER)

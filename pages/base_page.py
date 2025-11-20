from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Базовый класс для всех Page Objects"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator, timeout=10):
        """Найти элемент с явным ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=10):
        """Найти элементы с явным ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def wait_for_element_visible(self, locator, timeout=10):
        """Ожидание видимости элемента"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_clickable(self, locator, timeout=10):
        """Ожидание кликабельности элемента"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def click(self, locator, timeout=10):
        """Клик по элементу"""
        element = self.wait_for_element_clickable(locator, timeout)
        element.click()
    
    def send_keys(self, locator, text, timeout=10):
        """Ввод текста в элемент"""
        element = self.wait_for_element_visible(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator, timeout=10):
        """Получить текст элемента"""
        element = self.wait_for_element_visible(locator, timeout)
        return element.text
    
    def is_element_present(self, locator, timeout=5):
        """Проверить наличие элемента"""
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def is_element_visible(self, locator, timeout=5):
        """Проверить видимость элемента"""
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def scroll_down(self, pixels=500):
        """Прокрутить страницу вниз на указанное количество пикселей"""
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")


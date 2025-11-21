import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Найти элемент с явным ожиданием")
    def find_element(self, locator):
        wait = WebDriverWait(self.driver, 3)
        return wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти элементы с явным ожиданием")
    def find_elements(self, locator):
        wait = WebDriverWait(self.driver, 3)
        return wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Ожидание видимости элемента")
    def wait_for_element_visible(self, locator):
        wait = WebDriverWait(self.driver, 3)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание кликабельности элемента")
    def wait_for_element_clickable(self, locator):
        wait = WebDriverWait(self.driver, 3)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Клик по элементу")
    def click(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step("Ввод текста в элемент")
    def send_keys(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Проверить видимость элемента")
    def is_element_visible(self, locator):
        return self.wait_for_element_visible(locator)

    @allure.step("Прокрутить страницу вниз на указанное количество пикселей")
    def scroll_down(self, pixels=500):
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    @allure.step("Перейти по указанному URL")
    def navigate_to(self, url):
        self.driver.get(url)

    @allure.step("Найти элементы напрямую без ожидания")
    def find_elements_direct(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Навести курсор на элемент")
    def hover_over_element(self, element):
        ActionChains(self.driver).move_to_element(element).perform()

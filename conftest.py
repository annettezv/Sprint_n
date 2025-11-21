import shutil

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service
import allure
import os

from configs.urls import Urls
from pages.main_page import MainPage


@pytest.fixture(scope="function")
def driver():
    options = ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    chromedriver_path = shutil.which("chromedriver") or "/usr/local/bin/chromedriver"
    service = Service(chromedriver_path)
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(Urls.BASE_PAGE_URL)
    yield driver
    driver.quit()


@pytest.fixture(autouse=True)
def setup_for_taxi_order(driver):
    """Фикстура для настройки страницы заказа такси с введенными адресами"""
    main_page = MainPage(driver)
    main_page.open()
    main_page.enter_addresses(
        MainPage.ADDRESS_1,  # Хамовнический вал, 34
        MainPage.ADDRESS_2   # Зубовский бульвар, 37
    )
    yield


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для создания скриншотов при падении тестов"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        # Получаем driver из fixture
        if hasattr(item, "funcargs") and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            try:
                # Создаём скриншот
                screenshot = driver.get_screenshot_as_png()
                # Прикрепляем к Allure отчёту
                allure.attach(
                    screenshot,
                    name="screenshot",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Не удалось создать скриншот: {e}")


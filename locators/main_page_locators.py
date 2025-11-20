from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы для главной страницы"""
    
    # Поля адресов
    FROM_FIELD = (By.CSS_SELECTOR, "[placeholder*='Откуда'], input[data-testid*='from'], input[id*='from']")
    FROM_FIELD_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Откуда'], input[placeholder*='откуда']")
    FROM_FIELD_INPUT_ALT = (By.CSS_SELECTOR, "input[type='text']")
    TO_FIELD = (By.CSS_SELECTOR, "[placeholder*='Куда'], input[data-testid*='to'], input[id*='to']")
    TO_FIELD_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Куда'], input[placeholder*='куда']")
    TO_FIELD_INPUT_ALT = (By.CSS_SELECTOR, "input[type='text']")
    ADDRESS_SUGGESTION = (By.CSS_SELECTOR, ".suggest-item, .address-suggestion, [role='option']")
    SUGGESTION_LIST = (By.CSS_SELECTOR, ".suggest-item, .address-suggestion, [role='option'], li[class*='suggest'], div[class*='suggest']")
    
    # Карта
    MAP_CONTAINER = (By.CSS_SELECTOR, ".map, [class*='map'], [id*='map']")
    MAP_MARKERS = (By.CSS_SELECTOR, ".ymaps-2-1-79-placemark, [class*='marker'], [class*='placemark']")
    MARKER_POINT =(By.CSS_SELECTOR, ".ymaps-2-1-79-placemark, [class*='marker'], [class*='placemark'], img[src*='marker'], svg[class*='marker']")
    MARKER_IMG = (By.CSS_SELECTOR, ".ymaps-2-1-79-placemark, [class*='marker'], img, svg")

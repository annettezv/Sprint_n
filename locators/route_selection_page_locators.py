from selenium.webdriver.common.by import By


class RouteSelectionPageLocators:
    """Локаторы для блока выбора маршрута"""
    
    # Блок выбора маршрута
    ROUTE_SELECTION_BLOCK = (By.XPATH, "//div[@class='type-picker shown']")
    
    # Виды маршрута
    OPTIMAL_ROUTE_TAB = (By.XPATH, "//*[contains(text(), 'Оптимальный') or contains(text(), 'оптимальный')]")
    FAST_ROUTE_TAB = (By.XPATH, "//*[contains(text(), 'Быстрый') or contains(text(), 'быстрый')]")
    CUSTOM_ROUTE_TAB = (By.XPATH, "//div[text()='Свой']")
    
    # Текст для одинаковых адресов
    FREE_ROUTE_TEXT = (By.XPATH, "//*[contains(text(), 'Авто Бесплатно') or contains(text(), 'В пути 0 мин.')]")
    
    # Типы передвижения (активны только для "Свой")
    TRANSPORT_CAR = (By.XPATH, "//*[contains(text(), 'Машина') or contains(text(), 'машина')]")
    TRANSPORT_WALK = (By.XPATH, "//*[contains(text(), 'Пешком') or contains(text(), 'пешком')]")
    TRANSPORT_TAXI = (By.XPATH, "//*[contains(text(), 'Такси') or contains(text(), 'такси')]")
    TRANSPORT_BIKE = (By.XPATH, "//*[contains(text(), 'Велосипед') or contains(text(), 'велосипед')]")
    TRANSPORT_SCOOTER = (By.XPATH, "//*[contains(text(), 'Самокат') or contains(text(), 'самокат')]")
    TRANSPORT_DRIVE = (By.XPATH, ".//div[@class = 'type drive']")
    
    # Кнопки
    CALL_TAXI_BUTTON = (By.XPATH, "//*[contains(text(), 'Вызвать такси') or contains(text(), 'вызвать такси')]")
    BOOK_BUTTON = (By.XPATH, "//*[contains(text(), 'Забронировать') or contains(text(), 'забронировать')]")
    
    # Активный таб
    ACTIVE_TAB = (By.CSS_SELECTOR, "[class*='active'], [class*='selected'], [aria-selected='true']")
    
    # Время и стоимость маршрута
    ROUTE_TIME = (By.CSS_SELECTOR, "[class*='time'], [class*='Time'], [class*='duration']")
    ROUTE_COST = (By.CSS_SELECTOR, "[class*='cost'], [class*='Cost'], [class*='price']")


from selenium.webdriver.common.by import By


class WaitingPageLocators:
    """Локаторы для окна ожидания машины и завершённого заказа"""
    
    # Окно ожидания машины
    WAITING_WINDOW = (By.XPATH, "//div[text()='Поиск машины']")
    SEARCH_TIMER = (By.XPATH, "//div[@class='order-header-time']")
    CANCELLING_TEXT = (By.XPATH, "//div[text()='Отменить']")
    DETAILS_TEXT = (By.XPATH, "//div[text()='Детали']")
    
    # Окно совершенного заказа
    ORDER_COMPLETE_WINDOW = (By.XPATH, "//div[@class='order-header-title']")
    ORDER_WAITING_TIME_HEADER = (By.XPATH, "//div[@class='order-header-title']")
    TAXI_CAR_NUMBER = (By.XPATH, "//div[@class='number']")
    TAXI_CAR_IMG = (By.XPATH, "//img[@alt='Car']")
    # Картинка тарифа в правом верхнем углу
    TARIFF_IMAGE = (By.XPATH, "//img[contains(@class, 'tariff') or contains(@alt, 'tariff')]")
    DRIVER_RATING = (By.XPATH, "//div[@class='order-btn-rating']")
    DRIVER_NAME = (By.XPATH, "//div[@class='order-button']//following-sibling::div")
    DRIVER_PHOTO = (By.XPATH, "//div[@class='order-button']//following-sibling::img")

    
    # Кнопка "Детали"
    DETAILS_BUTTON = (By.XPATH, "//div[@class='order-btn-group' and ./div[text()='Детали']]")
    
    # Блок "Еще про поездку"
    MORE_ABOUT_TRIP = (By.XPATH, "//div[text()='Еще про поездку']")
    
    # Блок с деталями заказа
    ORDER_DETAILS = (By.CSS_SELECTOR, "[class*='details'], [class*='Details']")
    ORDER_COST_IN_DETAILS = (By.XPATH, "(//div[@class='o-d-sh'])[last()]")
    
    # Кнопка "Отмена"
    CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/preceding-sibling::button[@class='order-button']")


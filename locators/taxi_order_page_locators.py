from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:
    """Локаторы для страницы заказа такси"""
    
    # Форма заказа
    ORDER_FORM = (By.XPATH, "//div[@class='tariff-picker shown']")
    
    # Тарифы (поиск по тексту)
    TARIFF_WORK = (By.XPATH, "//div[text()='Рабочий']")
    TARIFF_CHATTing = (By.XPATH, "//div[text()='Разговорчивый']")
    TARIFF_VACATION = (By.XPATH, "///div[text()='Отпускной']")
    TARIFF_SLEEPY = (By.XPATH, "//div[text()='Сонный']")
    TARIFF_GLOSSY = (By.XPATH, "//div[text()='Глянцевый']")
    TARIFF_COMFORTING = (By.XPATH, "//div[text()='Утешительный']")
    
    # Все тарифы (через контейнер)
    ALL_TARIFFS = (By.XPATH, "//div[@class='tariff-cards']//div[@class='tcard' or @class='tcard active']")
    ACTIVE_TARIFF = (By.CSS_SELECTOR, "[class*='active'][class*='tariff'], [class*='selected'][class*='tariff'], [aria-selected='true']")
    
    # Информационная иконка для тарифа
    TARIFF_INFO_ICON = (By.CSS_SELECTOR, "[class*='info'], [class*='Info'], [title*='информация'], .info-icon, i")
    TOOLTIP = (By.XPATH, "//div[@class='tcard active']//div[@class='i-dPrefix']")
    
    # Поля формы
    PHONE_FIELD = (By.CSS_SELECTOR, ".np-text")
    PAYMENT_METHOD = (By.CSS_SELECTOR, ".pp-text")
    COMMENT_FIELD = (By.CSS_SELECTOR, ".input#comment")
    REQUIREMENTS_FIELD = (By.CSS_SELECTOR, ".reqs-head")
    
    # Чекбокс "Столик для ноутбука"
    LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//span[@class='slider round']")

    # Кнопка заказа
    ORDER_BUTTON = (By.XPATH, "//*[contains(text(), 'Ввести номер и заказать') or contains(text(), 'Заказать')]")
    ORDER_BUTTON_BY_TEXT = (By.XPATH, "//*[contains(text(), 'Заказать') or contains(text(), 'заказать')]")
    
    # Динамические локаторы для тарифов
    @staticmethod
    def get_tariff_by_name(tariff_name):
        """Получить локатор тарифа по названию"""
        return (By.XPATH, f"//*[contains(text(), '{tariff_name}')]")

    REQUIREMENTS_ARROW = (By.XPATH, "//div[@class='reqs-arrow']")
    
    # Локаторы для чекбокса "Столик для ноутбука"
    LAPTOP_TABLE_LABEL = (By.XPATH, "//label[contains(text(), 'Столик для ноутбука')]")
    CHECKBOX_IN_LABEL = (By.XPATH, ".//input[@type='checkbox']")
    
    @staticmethod
    def get_checkbox_by_id(checkbox_id):
        """Получить локатор чекбокса по ID"""
        return (By.ID, checkbox_id)
    
    LAPTOP_TABLE_BY_TEXT = (By.XPATH, "//*[contains(text(), 'Столик для ноутбука')]")
    
    # Локаторы для цены тарифа
    TARIFF_PARENT_ELEMENT = (By.XPATH, "./..")
    PRICE_ELEMENTS = (By.CSS_SELECTOR, "[class*='price'], [class*='cost']")
    
    # Локаторы для информационной иконки тарифа
    TARIFF_INFO_ICON_IN_TARIFF = (By.XPATH, "//div[@class='tcard active']//button")
    TARIFF_INFO_ICON_IN_PARENT = (By.CSS_SELECTOR, "[class*='info'], i")


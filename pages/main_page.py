import allure
from .base_page import BasePage
from locators.main_locators import MainLocators
from constants.urls import MAIN_URL

class MainPage(BasePage): # класс для главной страницы сайта
    
    @allure.step("Открыть главную страницу") # шаг для отчета allure
    def __init__(self, driver): # конструктор класса, открывает главную страницу при создании объекта
        super().__init__(driver)
        self.driver.get(MAIN_URL)
    
    @allure.step("Кликнуть по вопросу с индексом №{index}") # шаг для отчета allure с параметром index
    def click_question(self, index: int): # метод для клика по вопросу в разделе FAQ
        self.scroll_to_element(MainLocators.QUESTION(index))
        self.js_click(MainLocators.QUESTION(index))

    @allure.step("Проверить видимость ответа на вопрос с индексом №{index}") # шаг для отчета allure с параметром index
    def is_answer_visible(self, index: int) -> bool: # метод для проверки видимости ответа на вопрос в разделе FAQ
        panel = self.wait_for_element(MainLocators.ANSWER_PANEL(index))
        return panel.is_displayed()

    @allure.step("Получить текст ответа на вопрос с индексом №{index}") # шаг для отчета allure с параметром index
    def get_answer_text(self, index: int) -> str: # метод для получения текста ответа на вопрос в разделе FAQ
        return self.wait_for_element(MainLocators.ANSWER_PANEL(index)).text

    @allure.step("Кликнуть по ВЕРХНЕЙ кнопке 'Заказать'") # шаг для отчета allure
    def click_order_top(self): # метод для клика по верхней кнопке "Заказать"
        self.js_click(MainLocators.ORDER_BUTTON_TOP)

    @allure.step("Кликнуть по НИЖНЕЙ кнопке 'Заказать'") # шаг для отчета allure
    def click_order_bottom(self): # метод для клика по нижней кнопке "Заказать"
        self.scroll_to_element(MainLocators.ORDER_BUTTON_BOTTOM)
        self.js_click(MainLocators.ORDER_BUTTON_BOTTOM)
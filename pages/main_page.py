from .base_page import BasePage
from locators.main_locators import MainLocators
import time

class MainPage(BasePage): # класс для главной страницы сайта
    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get("https://qa-scooter.praktikum-services.ru/")

    def click_question(self, index): # метод для клика по вопросу в разделе FAQ
        element = self.wait_for_element(MainLocators.QUESTION(index))
        time.sleep(5.5)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.driver.execute_script("arguments[0].click();", element)

    def is_answer_visible(self, index): # метод для проверки видимости ответа на вопрос в разделе FAQ
        panel = self.wait_for_element(MainLocators.ANSWER_PANEL(index))
        return panel.is_displayed()

    def get_answer_text(self, index): # метод для получения текста ответа на вопрос в разделе FAQ
        return self.wait_for_element(MainLocators.ANSWER_PANEL(index)).text

    def click_order_button(self, position): # метод для клика по кнопке "Заказать" в зависимости от позиции (верхняя или нижняя)
        if position == "top":
            self.wait_for_element(MainLocators.ORDER_BUTTON_TOP).click()
        elif position == "bottom":
            element = self.wait_for_element(MainLocators.ORDER_BUTTON_BOTTOM)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            element.click()
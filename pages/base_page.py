from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.base_locators import BaseLocators

class BasePage: # базовый класс для всех страниц сайта, содержит общие методы для взаимодействия с элементами страницы
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=30): # метод для ожидания видимости элемента на странице
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def click_samokat_logo(self): # метод для клика по логотипу "Самокат" в шапке сайта, который должен возвращать нас на главную страницу
        self.wait_for_element(BaseLocators.SAMOKAT_LOGO).click()

    def click_yandex_logo(self): # метод для клика по логотипу "Яндекс" в шапке сайта, который должен открывать главную страницу Дзен в новой вкладке
        self.wait_for_element(BaseLocators.YANDEX_LOGO).click()
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.base_locators import BaseLocators

class BasePage: # базовый класс для всех страниц сайта, содержит общие методы для взаимодействия с элементами страницы
    def __init__(self, driver):
        self.driver = driver
    
    @allure.step("Открыть URL: {url}")
    def open(self, url): # метод для открытия страницы по URL
        self.driver.get(url)

    @allure.step("Ожидать элемент: {locator}")
    def wait_for_element(self, locator, timeout=15): # метод для ожидания видимости элемента на странице
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Прокрутка к элементу: {locator}")
    def scroll_to_element(self, locator): # метод для прокрутки к элементу
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Клик по элементу: {locator}")
    def js_click(self, locator): # метод для клика по элементу с помощью JavaScript
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Кликнуть по логотипу 'Самокат'")
    def click_samokat_logo(self): # метод для клика по логотипу "Самокат"
        self.js_click(BaseLocators.SAMOKAT_LOGO)

    @allure.step("Кликнуть по логотипу 'Яндекс'")
    def click_yandex_logo(self): # метод для клика по логотипу "Яндекс"
        self.js_click(BaseLocators.YANDEX_LOGO)
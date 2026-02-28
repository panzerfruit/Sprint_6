import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.title("Проверка переходов по логотипам") # заголовок для отчета allure
class TestLogos:
    @allure.title("Проверка клика по логотипу 'Самокат' -> Переход на главную страницу") # заголовок для теста в отчете allure
    @allure.step("Кликнуть по логотипу 'Самокат' в шапке сайта") # шаг для отчета allure
    def test_samokat_logo_redirect(self, driver): # тест для проверки клика по логотипу "Самокат" в шапке сайта, который должен возвращать нас на главную страницу
        main_page = MainPage(driver)
        main_page.click_order_top()
        order_page = OrderPage(driver)
        order_page.click_samokat_logo()
        assert driver.current_url == "https://qa-scooter.praktikum-services.ru/"
    
    @allure.title("Проверка клика по логотипу 'Яндекс' -> Переход на страницу Дзена") # заголовок для теста в отчете allure
    @allure.step("Кликнуть по логотипу 'Яндекс' в шапке сайта") # шаг для отчета allure
    def test_yandex_logo_redirect(self, driver): # тест для проверки клика по логотипу "Яндекс" в шапке сайта, который должен открывать главную страницу Дзен в новой вкладке
        main_page = MainPage(driver)
        main_page.click_yandex_logo()
        driver.switch_to.window(driver.window_handles[-1])
        WebDriverWait(driver, 10).until(EC.url_contains("dzen.ru"))
        assert "dzen.ru" in driver.current_url
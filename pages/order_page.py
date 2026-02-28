import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from locators.order_locators import OrderLocators
from constants.urls import ORDER_URL

class OrderPage(BasePage): # класс для страницы оформления заказа
    
    @allure.step("Открыть страницу оформления заказа") # шаг для отчета allure
    def open(self):
        self.driver.get(ORDER_URL)
    
    @allure.step("Заполнить пероснальные данные на странице - Для кого самокат") # шаг для отчета allure
    def fill_personal_data(self, name: str, surname: str, address: str, metro: str, phone: str): # метод для заполнения персональных данных на первом шаге оформления заказа
        self.wait_for_element(OrderLocators.NAME_INPUT).send_keys(name)
        self.wait_for_element(OrderLocators.SURNAME_INPUT).send_keys(surname)
        self.wait_for_element(OrderLocators.ADDRESS_INPUT).send_keys(address)

        metro_field = self.wait_for_element(OrderLocators.METRO_SELECT) # клик по полю выбора станции метро
        metro_field.click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderLocators.METRO_OPTION(metro))
        ).click()

        self.wait_for_element(OrderLocators.PHONE_INPUT).send_keys(phone) # заполнение поля с телефоном
    
    @allure.step("Кликнуть по кнопке 'Далее' на странице оформления заказа") # шаг для отчета allure
    def click_next(self): # метод для клика по кнопке "Далее" в форме заказа
        self.wait_for_element(OrderLocators.NEXT_BUTTON).click()

    @allure.step("Заполнить данные аренды") # шаг для отчета allure
    def fill_rental_data(self, date: str, period: str, color: str, comment: str): # метод для заполнения данных аренды на втором шаге оформления заказа
        date_field = self.wait_for_element(OrderLocators.DATE_INPUT)
        date_field.click()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

        period_field = self.wait_for_element(OrderLocators.PERIOD_SELECT) # клик по полю выбора срока аренды
        period_field.click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderLocators.PERIOD_OPTION(period))
        ).click()

        self.wait_for_element(OrderLocators.COLOR_CHECKBOX(color)).click() # выбор цвета самоката
        self.wait_for_element(OrderLocators.COMMENT_INPUT).send_keys(comment or "") # заполнение поля с комментарием (если комментарий не передан, отправляем пустую строку)
    
    @allure.step("Кликнуть по кнопке 'Заказать' на странице оформления заказа") # шаг для отчета allure
    def click_order(self): # метод для клика по кнопке "Заказать" на втором шаге оформления заказа
        self.wait_for_element(OrderLocators.ORDER_BUTTON).click()

    @allure.step("Подтвердить заказ в модальном окне") # шаг для отчета allure
    def confirm_order(self): # метод для подтверждения заказа в модальном окне
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(OrderLocators.CONFIRM_MODAL))
        self.wait_for_element(OrderLocators.CONFIRM_YES_BUTTON).click()

    @allure.step("Проверить успешность оформления заказа") # шаг для отчета allure
    def is_order_successful(self): # метод для проверки успешного оформления заказа по наличию заголовка "Заказ оформлен" в окне подтверждения заказа
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(OrderLocators.SUCCESS_HEADER))
        return "Заказ оформлен" in self.driver.find_element(*OrderLocators.SUCCESS_HEADER).text
        
    @allure.step("Проверить видимость ошибки с локатором {error_locator}") # шаг для отчета allure с параметром error_locator
    def is_error_visible(self, error_locator): # метод для проверки видимости ошибки на странице оформления заказа по переданному локатору
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(error_locator))
        error_elem = self.driver.find_element(*error_locator)
        return OrderLocators.VISIBLE_ERROR_CLASS in error_elem.get_attribute("class")
    
    @allure.step("Ожидать переход на страницу 'Про аренду'")
    def wait_for_rental_page(self): # метод для ожидания перехода на страницу "Про аренду" после клика по кнопке "Далее"
        WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(OrderLocators.RENTAL_PAGE_INDICATOR))
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from locators.order_locators import OrderLocators

class OrderPage(BasePage): # класс для страницы оформления заказа
    def fill_personal_data(self, name, surname, address, metro, phone): # метод для заполнения личных данных в форме заказа
        self.wait_for_element(OrderLocators.NAME_INPUT).send_keys(name)
        self.wait_for_element(OrderLocators.SURNAME_INPUT).send_keys(surname)
        self.wait_for_element(OrderLocators.ADDRESS_INPUT).send_keys(address)
        
        metro_field = self.wait_for_element(OrderLocators.METRO_SELECT)
        metro_field.click()
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderLocators.METRO_OPTION(metro))).click()
        
        self.wait_for_element(OrderLocators.PHONE_INPUT).send_keys(phone)

    def click_next(self): # метод для клика по кнопке "Далее" в форме заказа
        self.wait_for_element(OrderLocators.NEXT_BUTTON).click()

    def fill_rental_data(self, date, period, color=None, comment=None): # метод для заполнения данных о прокате на втором шаге оформления заказа
        date_field = self.wait_for_element(OrderLocators.DATE_INPUT)
        date_field.click()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)
        
        period_field = self.wait_for_element(OrderLocators.PERIOD_SELECT)
        period_field.click()
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderLocators.PERIOD_OPTION(period))).click()
        
        if color:
            self.wait_for_element(OrderLocators.COLOR_CHECKBOX(color)).click()
        
        if comment:
            self.wait_for_element(OrderLocators.COMMENT_INPUT).send_keys(comment)

    def click_order(self): # метод для клика по кнопке "Заказать" на втором шаге оформления заказа
        self.wait_for_element(OrderLocators.ORDER_BUTTON).click()

    def confirm_order(self): # метод для подтверждения заказа в модальном окне
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(OrderLocators.CONFIRM_MODAL))
        self.wait_for_element(OrderLocators.CONFIRM_YES_BUTTON).click()

    def is_order_successful(self): # метод для проверки успешного оформления заказа по наличию заголовка "Заказ оформлен" в окне подтверждения заказа
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(OrderLocators.SUCCESS_HEADER))
        return "Заказ оформлен" in self.driver.find_element(*OrderLocators.SUCCESS_HEADER).text
        
    # Метод для проверки видимости ошибок в полях формы заказа
    def is_error_visible(self, error_locator):
        try:
            error_elem = self.driver.find_element(*error_locator)
            return OrderLocators.VISIBLE_ERROR_CLASS in error_elem.get_attribute("class")
        except:
            return False
    
    def is_on_rental_page(self): # метод для проверки, что мы не перешли на страницу выбора даты и срока аренды (для негативных тестов)
        try:
            WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(OrderLocators.RENTAL_PAGE_INDICATOR))
            return True
        except:
            return False
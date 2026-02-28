import pytest
import allure
from selenium.common.exceptions import TimeoutException
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.order_locators import OrderLocators

@allure.title("Проверка негативного сценария оформления заказа") # заголовок для отчета allure
class TestNegativeOrder:
    negative_data = [
    # имя: латиница, цифры, знаки, короткое (<2), длинное (>15)
    ("name", "Romeo", "Ожидаем ошибку для латиницы в имени"),
    ("name", "М3тр", "Ожидаем ошибку для цифр в имени"),
    ("name", "АРТУР!", "Ожидаем ошибку для знаков в имени"),
    ("name", "А", "Ожидаем ошибку для короткого имени"),
    ("name", "ШлаСашаПоШоссеИСосалаСушку", "Ожидаем ошибку для длинного имени"),
    
    # фамилия: латиница, цифры, знаки, короткое (<2)
    ("surname", "IsDead", "Ожидаем ошибку для латиницы в фамилии"),
    ("surname", "Пупови4", "Ожидаем ошибку для цифр в фамилии"),
    ("surname", "Овсянников!", "Ожидаем ошибку для знаков в фамилии"),
    ("surname", "Б", "Ожидаем ошибку для короткой фамилии"),
    
    # адрес: латиница, знаки кроме -
    ("address", "Lermontov st, 1", "Ожидаем ошибку для латиницы в адресе"),
    ("address", "Гроув Стрит! 1", "Ожидаем ошибку для знаков кроме - в адресе"),
    
    # телефон: короткий (<10), длинный (>13), не цифры
    ("phone", "+799912345", "Ожидаем ошибку для короткого телефона"),
    ("phone", "+78800555355555555", "Ожидаем ошибку для длинного телефона"),
    ("phone", "+7aбобусaaaa", "Ожидаем ошибку для не-цифр в телефоне"),
]
    @pytest.mark.parametrize("field, invalid_value, description", negative_data)
    @allure.title("Негативный ввод: {description}")
    def test_invalid_input(self, driver, field, invalid_value, description):
        main_page = MainPage(driver)
        main_page.click_order_top()
        order_page = OrderPage(driver)
        
        # валидный набор данных
        data = {
            "name": "Алёша",
            "surname": "Поповский",
            "address": "ул. Сургутная, 1",
            "metro": "1",
            "phone": "+77777777777"
        }
        if field == "name":
            name = invalid_value
            surname = data["surname"]
            address = data["address"]
            phone = data["phone"]
        elif field == "surname":
            name = data["name"]
            surname = invalid_value
            address = data["address"]
            phone = data["phone"]
        elif field == "address":
            name = data["name"]
            surname = data["surname"]
            address = invalid_value
            phone = data["phone"]
        elif field == "phone":
            name = data["name"]
            surname = data["surname"]
            address = data["address"]
            phone = invalid_value
        metro = data["metro"]
        
        order_page.fill_personal_data(name, surname, address, metro, phone) # заполняем форму заказа с одним невалидным полем
        order_page.click_next() # кликаем "Далее" и ожидаем ошибку, не переходя на второй шаг оформления заказа
        
        # проверка ошибки
        if field == "name":
            assert order_page.is_error_visible(OrderLocators.NAME_ERROR)
        elif field == "surname":
            assert order_page.is_error_visible(OrderLocators.SURNAME_ERROR)
        elif field == "address":
            assert order_page.is_error_visible(OrderLocators.ADDRESS_ERROR)
        elif field == "phone":
            assert order_page.is_error_visible(OrderLocators.PHONE_ERROR)
        
        # проверяем, что не перешли на следующий оформления заказа и остались на главной странице заказа
        with pytest.raises(TimeoutException, message="Перешли на страницу 'Про аренду', хотя не должны были"):
            order_page.wait_for_rental_page()
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.order_locators import OrderLocators
import time

# негативные данные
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

class TestNegativeOrder:
    @pytest.mark.parametrize("field, invalid_value, description", negative_data)
    def test_invalid_input(self, driver, field, invalid_value, description):
        main_page = MainPage(driver)
        main_page.click_order_button("top")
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
        
        order_page.fill_personal_data(name, surname, address, metro, phone)
        order_page.click_next()
        time.sleep(1)
        
        # проверка ошибки
        if field == "name":
            assert order_page.is_error_visible(OrderLocators.NAME_ERROR)
        elif field == "surname":
            assert order_page.is_error_visible(OrderLocators.SURNAME_ERROR)
        elif field == "address":
            assert order_page.is_error_visible(OrderLocators.ADDRESS_ERROR)
        elif field == "phone":
            assert order_page.is_error_visible(OrderLocators.PHONE_ERROR)
        
        # проверяем, что не перешли на следующий оформления заказа
        assert not order_page.is_on_rental_page()
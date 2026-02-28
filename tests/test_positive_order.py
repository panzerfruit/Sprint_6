import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.title("Проверка позитивного сценария оформления заказа") # заголовок для отчета allure
class TestPositiveOrder: # класс для тестов позитивного сценария оформления заказа через верхнюю и нижнюю кнопку "Заказать" на главной странице сайта
    positive_personal_data = [
    {"name": "Артур", "surname": "Блекуфовск", "address": "ул. ЧСВшная, 1", "metro": "13", "phone": "+79996669696"},
    {"name": "Михад", "surname": "Палыч", "address": "пр. Амёбная, 13-1", "metro": "123", "phone": "+780005553555"},
]
    colors = ["black", "grey"]
    @pytest.mark.parametrize("position", ["top", "bottom"])
    @pytest.mark.parametrize("personal_data", positive_personal_data)
    @pytest.mark.parametrize("color", colors)
    @allure.title("Оформление заказа через {position} кнопку, цвет {color}")
    def test_order_flow(self, driver, position, personal_data, color, future_date): # тест для проверки позитивного сценария оформления заказа по разным позициям кнопки "Заказать", разным данным и цветам самоката
        main_page = MainPage(driver)

        if position == "top": # кликаем по верхней кнопке "Заказать" на главной странице
            main_page.click_order_top()
        else: # кликаем по нижней кнопке "Заказать" на главной странице
            main_page.click_order_bottom()

        order_page = OrderPage(driver) # создаем объект страницы оформления заказа и выполняем шаги оформления заказа с переданными данными, цветом и будущей датой аренды, а также проверяем успешность оформления заказа
        order_page.fill_personal_data(personal_data["name"], personal_data["surname"], personal_data["address"], personal_data["metro"], personal_data["phone"])
        order_page.click_next()
        order_page.fill_rental_data(future_date, "сутки", color, "Тестовый комментарий")
        order_page.click_order()
        order_page.confirm_order()
        assert order_page.is_order_successful()
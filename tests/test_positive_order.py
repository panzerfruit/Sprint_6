import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage

# позитивные данные
positive_personal_data = [
    {"name": "Артур", "surname": "Блекуфовск", "address": "ул. ЧСВшная, 1", "metro": "13", "phone": "+79996669696"},
    {"name": "Михад", "surname": "Палыч", "address": "пр. Амёбная, 13-1", "metro": "123", "phone": "+780005553555"},
]

colors = ["black", "grey"]

class TestPositiveOrder:
    @pytest.mark.parametrize("position", ["top", "bottom"])
    @pytest.mark.parametrize("personal_data", positive_personal_data)
    @pytest.mark.parametrize("color", colors + [None])
    def test_order_flow(self, driver, position, personal_data, color, future_date):
        main_page = MainPage(driver)
        main_page.click_order_button(position)
        order_page = OrderPage(driver)
        order_page.fill_personal_data(
            personal_data["name"],
            personal_data["surname"],
            personal_data["address"],
            personal_data["metro"],
            personal_data["phone"]
        )
        order_page.click_next()
        order_page.fill_rental_data(future_date, "сутки", color, None)
        order_page.click_order()
        order_page.confirm_order()
        assert order_page.is_order_successful()
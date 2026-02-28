import pytest
import allure
from pages.main_page import MainPage
from data.faq_data import faq_data

@allure.title("Проверка раздела 'Вопросы о важном' (FAQ)")
class TestFAQ: # класс для тестов раздела FAQ на главной странице сайта
    @pytest.mark.parametrize("index, expected_text", faq_data)
    @allure.title("Проверка вопроса FAQ №{index}")
    def test_faq_question(self, driver, index, expected_text): # тест для проверки отображения ответа на вопрос в разделе FAQ по индексу вопроса и ожидаемому тексту ответа
        main_page = MainPage(driver)
        main_page.click_question(index)
        assert main_page.is_answer_visible(index)
        assert main_page.get_answer_text(index) == expected_text
from selenium.webdriver.common.by import By

class MainLocators:
    QUESTION = lambda index: (By.ID, f"accordion__heading-{index}") # панель с вопросами в разделе "Вопросы о важном"
    ANSWER_PANEL = lambda index: (By.ID, f"accordion__panel-{index}") # панель с ответами в разделе "Вопросы о важном"
    ORDER_BUTTON_TOP = (By.CSS_SELECTOR, ".Button_Button__ra12g") # кнопка "Заказать" в шапке сайта
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton__1_cWm')]//button[contains(@class, 'Button_Button__ra12g')]") # кнопка "Заказать" внизу страницы
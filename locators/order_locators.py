from selenium.webdriver.common.by import By

class OrderLocators:
    # Первый шаг оформления заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']") # поле для ввода имени в форме заказа
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']") # поле для ввода фамилии в форме заказа
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']") # поле для ввода адреса в форме заказа
    METRO_SELECT = (By.CLASS_NAME, "select-search__input") # кнопка для выбора станции метро в форме заказа
    METRO_OPTION = lambda value: (By.XPATH, f"//button[@value='{value}']/div") # опция для выбора станции метро в форме заказа, принимает значение value (например, "1" для первой станции "Бульвар Рокоссовского")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']") # поле для ввода телефона в форме заказа
    NEXT_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and text()='Далее']") # кнопка "Далее" в форме заказа
    
    # Второй шаг оформления заказа
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") # поле для ввода даты в форме заказа
    PERIOD_SELECT = (By.CLASS_NAME, "Dropdown-placeholder") # кнопка для выбора срока аренды в форме заказа
    PERIOD_OPTION = lambda text: (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{text}']") # опция для выбора срока аренды в форме заказа, принимает текст (например, "сутки" для 1 дня)
    COLOR_CHECKBOX = lambda id: (By.ID, id) # чекбокс для выбора цвета самоката в форме заказа, принимает id (например, "black" для черного цвета)
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']") # поле для ввода комментария для курьера в форме заказа
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons__1xGrp')]/button[text()='Заказать']") # кнопка "Заказать" на втором шаге оформления заказа
    
    # Окно подтверждения заказа
    CONFIRM_MODAL = (By.CLASS_NAME, "Order_Modal__YZ-d3") # модальное окно с подтверждением заказа
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[text()='Да']") # кнопка "Да" в окне подтверждения заказа
    SUCCESS_HEADER = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ") # заголовок с текстом "Заказ оформлен" в окне подтверждения заказа

    # Локаторы ошибок
    NAME_ERROR = (By.XPATH, "//div[contains(@class, 'Input_ErrorMessage__3HvIb Input_Visible___syz6') and text()='Введите корректное имя']") # сообщение об ошибке для поля имени в форме заказа
    SURNAME_ERROR = (By.XPATH, "//div[contains(@class, 'Input_ErrorMessage__3HvIb Input_Visible___syz6') and text()='Введите корректную фамилию']") # сообщение об ошибке для поля фамилии в форме заказа
    ADDRESS_ERROR = (By.XPATH, "//div[contains(@class, 'Input_ErrorMessage__3HvIb Input_Visible___syz6') and text()='Введите корректный адрес']") # сообщение об ошибке для поля адреса в форме заказа
    PHONE_ERROR = (By.XPATH, "//div[contains(@class, 'Input_ErrorMessage__3HvIb Input_Visible___syz6') and text()='Введите корректный номер']") # сообщение об ошибке для поля телефона в форме заказа
    
    # Для проверки видимости ошибок
    VISIBLE_ERROR_CLASS = "Input_Visible___syz6"
    
    # Элемент следующей страницы (для проверки не-перехода)
    RENTAL_PAGE_INDICATOR = (By.XPATH, "//div[contains(@class, 'Order_Header__BZXOb')]//div[text()='Про аренду']") # Заголовок второй формы
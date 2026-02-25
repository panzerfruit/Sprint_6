import pytest
from selenium import webdriver
from datetime import datetime, timedelta

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture
def future_date():
    return (datetime.now() + timedelta(days=1)).strftime("%d.%m.%Y")
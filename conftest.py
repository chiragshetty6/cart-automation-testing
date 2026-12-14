import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options)
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

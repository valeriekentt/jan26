import pytest
from selenium.webdriver.chrome.options import Options
from selenium import webdriver

@pytest.fixture #fixture is preconditions for tests!
def driver():
    options = Options()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

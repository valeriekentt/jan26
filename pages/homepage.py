
from selenium.webdriver.common.by import By


class HomePage:

    def __init__(self, driver):
        self.driver = driver #self means the page

    def open(self):
        self.driver.get("https://demoblaze.com/index.html") 

    def click_galaxy_s6(self):
        galaxy_s6 = self.driver.find_element(By.XPATH, "//a[text()='Samsung galaxy s6']")
        galaxy_s6.click()

    def click_monitors(self):
        monitors_link = self.driver.find_element(By.CSS_SELECTOR, "[onclick=\"byCat('monitor')\"]")
        monitors_link.click()

    def check_number_of_monitors(self, expected_count):
        monitor_items = self.driver.find_elements(By.CSS_SELECTOR, '.card')
        assert len(monitor_items) == expected_count
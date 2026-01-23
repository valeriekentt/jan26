
class ProductPage:
    def __init__(self, driver):
        self.driver = driver

    def check_title_is(self, expected_title):
        page_title = self.driver.find_element("tag name", "h2")
        assert page_title.text == expected_title

    
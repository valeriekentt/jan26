from selenium.webdriver.common.by import By
import time
from pages.homepage import HomePage
from pages.product import ProductPage


def test_open_s6(driver):  #for this test we have preconditions called browser - need to do them first
    
    homepage = HomePage(driver) #create object of HomePage class
    homepage.open()  #call method open from HomePage class  to open the page
    homepage.click_galaxy_s6()  #call method click_galaxy_s6 from HomePage class to click on the link
    product_page = ProductPage(driver)  #create object of ProductPage class
    product_page.check_title_is("Samsung galaxy s6")  #call method check_title_is from ProductPage class to check the title         
    

def test_two_monitors(driver):
    homepage = HomePage(driver)
    homepage.open()
    homepage.click_monitors()
    time.sleep(3)  # Wait for the page to load
    homepage.check_number_of_monitors(2)  # Verify that there are 2 monitors displayed

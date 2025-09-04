import time
import unittest
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert

class DemoBlazeTest(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.demoblaze.com/")

    def test_purchase(self):
        driver = self.driver

        #producto 1
        driver.find_element(By.LINK_TEXT,"Samsung galaxy s6").click
        time.sleep(2)
        driver.find_element(By.LINK_TEXT,"Add to card").click
        time.sleep(2)  
        Alert(driver).accept()
        driver.find_element(By.LINK_TEXT,"home").click

        #producto 2
        driver.find_element(By.LINK_TEXT,"Nokia lumia 1520").click
        time.sleep(2)
        driver.find_element(By.LINK_TEXT,"Add to card").click
        time.sleep(2)  
        Alert(driver).accept()
        driver.find_element(By.LINK_TEXT,"Cart").click

        # carrito
        time.sleep(3)
        assert "Samsung galaxy s6" in driver.page_source
        assert "Nokia lumia 1520" in driver.page_source

        # formulario
        driver.find_element(By.XPATH, "//button[text()= 'Place Order']").click
        time.sleep(1)
        driver.find_element(By.ID, "name").send_keys("Rosa Herrera")
        driver.find_element(By.ID, "country").send_keys("Ecuador")
        driver.find_element(By.ID, "city").send_keys("Guayaquil")
        driver.find_element(By.ID, "card").send_keys("1203320963")
        driver.find_element(By.ID, "month").send_keys("12")
        driver.find_element(By.ID, "year").send_keys("2025")
        driver.find_element(By.XPATH, "//button[text() = 'Purchase']").click

        # compra
        time.sleep(2)
        assert "Gracias por su compra!" in driver.page_source

        def tearDown(self):
            self.driver.quit()


    if __name__ == "__main__":
        unittest.main()
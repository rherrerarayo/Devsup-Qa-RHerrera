import unittest
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SauceDemoTest(unittest.TestCase):
    def setUp(self):
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--windows-size=1920,1980")
        self.driver = webdriver.chrome(options=options)
        self.driver.get("https://www.saucedemo.com/")

    def Test_Purchase(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)
        
        wait.until(EC.visibility_of_element_located((By,id, "user-name"))).send_keys("standard_user")    
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()


        #Agregar productos
        wait.until(EC.element_to_be_clickable((By,id,"Add-to-cart-Sauce-Labs-Backpack"))).click()
        wait.until(EC.element_to_be_clickable((By,id,"Add-to-cart-Sauce-Labs-Onesie"))).click()

        #carrito
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))).click()
        self.assertTrue(driver.current_url.endswith("/cart.html"), "No se redirigio al carrito")

        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "checkout"))).click()
       
        #formulario
        wait.until(EC.visibility_of_element_located((By,id, "first-name"))).send_keys("Rosa")
        driver.find_element(By.ID, "last-name").send_keys("Herrera")
        driver.find_element(By.ID, "postal-code").send_keys("090703")
        driver.find_element(By.ID, "Continue").click()
        
        driver.find_element(By.XPATH, "//button[text()= 'Continue']").click
        assert driver.current_url.endswith("/checkout-step-one.html"), "No confirmo"

        wait.until(EC.element_to_be_clickable((By,id,"Finish"))).click()

        #msj
        confirmation = wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"Complete-heder"))).text
        self.assertIn("Thank you for your order!" ,confirmation , "No se mostro mensaje")

        wait.until(EC.element_to_be_clickable((By,id,"Back Home"))).click()
        driver.find_element(By.XPATH, "//button[text()= 'Back Home']").click
        self.assertTrue(driver.current_url.endswith("/inventory.html"), "No volvio al inicio")

    def tearDown(self):
        self.driver.quit()


    if __name__ == "__main__":
        unittest.main(verbosity=2)
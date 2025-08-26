from selenium.webdriver.common.by import By
import time

class Checkout:
    def __init__(self,driver):
        self.driver=driver
    def place_order(self):
        time.sleep(2)
        self.driver.find_element(By.XPATH,"//a[normalize-space()='Cart']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//button[normalize-space()='Place Order']").click()
        time.sleep(2)
        self.driver.find_element(By.ID, "name").send_keys("Azhar Khan")
        self.driver.find_element(By.ID, "country").send_keys("Pakistan")
        self.driver.find_element(By.ID, "city").send_keys("Lahore")
        self.driver.find_element(By.ID, "card").send_keys("1234567890")
        self.driver.find_element(By.ID, "month").send_keys("09")
        self.driver.find_element(By.ID, "year").send_keys("2024")
        self.driver.find_element(By.XPATH, "//button[normalize-space()='Purchase']").click()
        time.sleep(10)




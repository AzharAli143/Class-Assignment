import driver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
# Initialize Chrome WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# Open the target website
# driver.get("https://facebook.com")
# # Locate elements and perform actions
# driver.find_element(By.XPATH, "//input[@id='email']").send_keys("Azhar Ali")
# driver.find_element(By.CSS_SELECTOR, "#pass").send_keys("Password@123")
# element = (driver.find_element(By.XPATH, "//div[@class='_9lsa']")).click()
# element1 = driver.find_element(By.NAME,"login")
# element1.click()

# Example for another site (commented out)
driver.get("https://petstore.octoperf.com/actions/Account.action?signonForm=")
element = driver.find_element(By.LINK_TEXT, "Register Now!").click()
element1 = driver.find_element(By.PARTIAL_LINK_TEXT, "OctoPerf")
element1.click()

input("Press enter to continue...")


from selenium.webdriver.common.by import By
# from selenium.webdriver.remote.webelement import WebElement
# from selenium.webdriver.support.select import Select
# from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
# driver.get("https://the-internet.herokuapp.com/")
driver.get("https://preprod.ikhub.biz/")
# driver.get("https://www.w3schools.com/howto/howto_css_switch.asp")
driver.maximize_window()
close = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div/form/div[1]/div/input").click()
close = driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div[2]/div[2]/div/form/div[1]/div/input").send_keys("Preprod")
# driver.execute_script("window.scrollTo(0,5000);")
# dropdown=Select(driver.find_element(By.ID,'dropdown'))
# dropdown.select_by_visible_text("Option 2")
# checkbox = driver.find_element(By.XPATH, '//input[1]')
# checkbox.click()
# toggle = driver.find_element(By.XPATH, "//label[@class='switch w3-margin-right']//div[@class='slider round']")
# toggle.click()

# driver.implicitly_wait(20)
# driver.implicitly_wait(10)
# screenshot_path = "applitools_screenshot.png"
# driver.save_screenshot(screenshot_path)
# start = driver.find_element(By.CLASS_NAME,'mdc-switch__track')
# start.click()
# driver.execute_script("window.scrollTo(0,1000);")

# click start button = driver.find_element(By.CSS_SELECTOR, "div[id='start'] button")
# click start button.click()
#
# print("Start button clicked, waiting for text that is 'Hello World'...")

# hello text = WebDriverWait(driver, 10).until(
#     EC.visibility_of_element_located ((By.ID, "finish"))
# )

# print("Text appeared:", hello text.text)
input("Press Enter to continue...")
import pytest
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
# driver.get("https://www.w3schools.com/howto/howto_css_switch.asp")
@pytest.mark.skip(reason="this is a test")
def test_openbrowser():
    driver.get("https://the-internet.herokuapp.com/")
    driver.quit()

def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def test_add():
    print(add(5, 5))

@pytest.mark.xfail(reason="this is a known defect")
def test_sub():
    print(sub(5, 10))
@pytest.mark.smoke(reason="this feature is not implemented")
def test_smoke():
    print("running smoke test")
@pytest.mark.regression(reason="For regression testing")
def test_regression():
    print("running regression test")
@pytest.mark.parametrize("name",["QA Automation", "Course"])
def test_parametrize(name):
    print(f"looking for {name}")
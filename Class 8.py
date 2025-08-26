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

@pytest.fixture()
def hello_name():
    data={"name":"Azhar"}
    yield data
    print("testing this data using fixture")
def test_1(hello_name):
    print("test 1 is running with :" , hello_name["name"])
@pytest.fixture(params=[1,2,3])
def sampledata(request):
    return request.param
def test_multiplication(sampledata):
    result = sampledata*2
    print(f"result={result}")
#Assertions
def test_add_():
    a=5
    b=6
    assert a+b == 0
def test_sub_():
    a=5
    b=6
    assert a-b!= -1
# Boolean assertion
def test_positive_number():
    num=5
    assert num>8
# Membership Assertion
def test_fruit():
    fruit = {"apple","orange","peach"}
    assert "mango" in fruit

def test_length():
    num=(1,2,3,4)
    assert len(num)!=7

# multiply assertion
def test_mutliple():
    num=6
    assert num>0
    assert num%3.3==0
    assert isinstance(num,int)

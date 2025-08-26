from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://www.google.com")
# Program to add two numbers

# Input from user
num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))

# Add the numbers
sum = num1 + num2

# Display the result
print("The sum is:", sum)
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://invu.ge")
time.sleep(2)

# Click on the "Sign In" button
driver.find_element(By.XPATH, "//a[@class='secondary-button']").click()
time.sleep(2)

# Click on the “Sign up here” button
driver.find_element(By.XPATH, "//button[contains(text(),'დარეგისტრირდით აქ')]").click()
time.sleep(2)

# Enter the first name
driver.find_element(By.XPATH, "//input[@id='firstName']").send_keys("Eteri")
# Enter the last name
driver.find_element(By.XPATH, "//input[@id='lastName']").send_keys("Papiashvili")
# Enter the email address
driver.find_element(By.XPATH, "//input[@id='email']").send_keys("eto.papiashvili12#gmail.com")
# Enter the password
driver.find_element(By.XPATH, "//input[@id='password']").send_keys("Test123")
# Confirm the password
driver.find_element(By.XPATH, "//input[@id='confirmPassword']").send_keys("Test123")

# Click on the “Create account” button
driver.find_element(By.XPATH, "//button[contains(text(),'ანგარიშის შექმნა')]").click()
time.sleep(3)

driver.quit()

from selenium import webdriver
import time

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

# Open invu.ge
driver.get("https://invu.ge")

# Optional: wait for a few seconds to view the page
time.sleep(5)

# Close the browser
driver.quit()

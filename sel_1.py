import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.google.com")
driver.maximize_window()

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("selenium")
search_box.send_keys(Keys.ENTER)
time.sleep(20)

button = driver.find_element(By.XPATH, "btnk")
button.click()
time.sleep(20)
driver.back()
time.sleep(20)
driver.forward()
time.sleep(20)

driver.quit()

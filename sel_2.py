from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()

time.sleep(5)

select = driver.find_element(By.XPATH, "//a[normalize-space()='Electronics']")
select.click()

select1 = driver.find_element(By.XPATH, "//a[normalize-space()='Audio']")
select1.click()

time.sleep(5)

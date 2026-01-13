
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()

# Locate search box and type
search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys("iphones")
search_box.send_keys(Keys.ENTER)

driver.find_element(By.ID, "nav-search-submit-button").click()


#this will not work now cause google backend is changed

list = driver.find_elements(
    By.XPATH,
    "//span[contains(@class,'a-size-medium a-color-base a-text-normal']"
)
print(str(len(list)) + " items found")

for i in list:
    print(i.text)

driver.quit()























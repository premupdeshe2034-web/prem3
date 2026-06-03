import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.mobikwik.com/")

driver.maximize_window()
time.sleep(5)

#login btn the main page
driver.find_element(By.XPATH,"(//span[text()='Login'])[1]").click()
time.sleep(4)

#enter mob num from hidden division popup
driver.find_element(By.XPATH,"//input[@aria-label='Enter Mobile Number']").send_keys("1234567890")
time.sleep(4)
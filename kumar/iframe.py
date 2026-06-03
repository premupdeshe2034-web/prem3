import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demoqa.com/frames?utm_source=chatgpt.com")
#driver.maximize_window()
time.sleep(5)
driver.switch_to.frame(driver.find_element(By.XPATH,'(//div[@class="header-text"])[1]'))
driver.switch_to.frame(driver.find_element(By.XPATH,'//span[text()="Text Box"]'))

time.sleep(5)
import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.find_element(By.XPATH,'//span[text()="Create new account"]').click()
driver.find_element(By.XPATH,'(//input[@type="text"])[3]').send_keys("abs")
time.sleep(6)
import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
# driver.find_element(By.XPATH,"//input[@type="text"]").send_
driver.find_element(By.XPATH, "//input[@type='text']").send_keys("prem")
# driver.find_element(By.XPATH,"//input[@type='text']").send_keys()
time.sleep(2)
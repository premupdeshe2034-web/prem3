import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.get("https://www.google.com/")
driver.maximize_window()

time.sleep(4)
driver.forward()

time.sleep(3)
driver.back()
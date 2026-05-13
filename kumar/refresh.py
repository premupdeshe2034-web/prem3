import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.refresh()
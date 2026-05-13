import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(4)
# driver.maximize_window()

# time.sleep(3)
# driver.minimize_window()
driver.fullscreen_window()
time.sleep(3)
import time

from selenium.webdriver.support.ui import Select
from selenium import webdriver
from webdriver_manager.core.driver import Driver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/r.php")
driver.maximize_window()
#driver.find_element(By.XPATH,'//span[text()="Create new account"]').click()
month=driver.find_element(By.XPATH,'//span[text()="January"]')


s=select(month)
s.select_by_visible_text("January")
time.sleep(100)
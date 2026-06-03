
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demoqa.com/webtables")

driver.maximize_window()
time.sleep(3)

allrows=driver.find_element(By.XPATH,"//table[@class='-striped -highlight table table-striped table-bordered table-hover']//tr]")
print(len(allrows))
time.sleep(3)
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
driver.maximize_window()

# step 1: identify dropdown element
login=driver.find_element(By.XPATH,"//span[text()='Login']")
time.sleep(5)

#step 2:create object of action chainclass with web
act=ActionChains(driver)

act.move_to_element(login).perform()
time.sleep(5)

#click on order link from dropdown
driver.find_element(By.XPATH," //div[text()='Orders']").click()
time.sleep(5)










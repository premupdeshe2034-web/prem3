import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.stepcampus.in/playground")
driver.maximize_window()

driver.find_element(By.XPATH,"//a[text()='Open Selenium Docs in New Tab']").click()
time.sleep(5)

#get child wondows id/adress

allids=driver.window_handles
     #it will take us to chils window 1,0 means parent window


#switch to child window
driver.switch_to.window(allids[1])
driver.find_element(By.XPATH,"//a[@id='navbarDropdown']" ).click()
time.sleep(5)


driver.switch_to.window(allids[0])
driver.find_element(By.XPATH,"//a[text()='Contact']").click()
time.sleep(5)
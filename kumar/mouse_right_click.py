import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
driver.maximize_window()

cart=driver.find_element(By.XPATH,"//span[text()='Cart']")
act=ActionChains(driver)

#1st app
#act.move_to_element(cart).context_click().perform() #1st approach

#2nd approach for right click
act.move_to_element(cart).perform()
act.context_click().perform()

#act.click(cart).perform()
time.sleep(5)







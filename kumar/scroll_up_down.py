import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
#driver.maximize_window()

instalink=driver.find_element(By.XPATH,"//a[text()='Instagram']")
act=ActionChains(driver)

#sirf page ko scroll karta hai, click nahi karta
act.scroll_to_element(instalink).perform()

#click krne ke liye
instalink.click()
time.sleep(4)
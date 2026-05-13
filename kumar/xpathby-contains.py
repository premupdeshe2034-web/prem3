import time
from selenium import webdriver
from webdriver_manager.core.driver import Driver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.find_element(By.XPATH,'//input[contains(@id,"_R_64mkqsr9pb6amH1_")]').send_keys("wed")
time.sleep(6)
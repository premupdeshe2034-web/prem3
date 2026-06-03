import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get(" https://practice.expandtesting.com/scrollbars")
driver.maximize_window()

act=ActionChains(driver)

#scroll down
act.scroll_by_amount(0,300).perform()
time.sleep(3)

#scroll up
act.scroll_by_amount(0,-180).perform()
time.sleep(3)
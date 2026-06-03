import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demo.guru99.com/test/simple_context_menu.html")
driver.maximize_window()

cart=driver.find_element(By.XPATH,"//button[text()='Double-Click Me To See Alert']")
act=ActionChains(driver)

act.double_click(cart).perform()
time.sleep(3)

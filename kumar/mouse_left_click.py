import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.devtools.v145.fed_cm import click_dialog_button
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/tv-and-appliances-inline-ab-at-store?pageUID=1779692725034")
driver.maximize_window()

cart=driver.find_element(By.XPATH,"//span[text()='Cart']")
act=ActionChains(driver)

#1st approach
#act.move_to_element(cart).click().perform()

#2nd approach
# act.move_to_element(cart).perform()
# act.click(cart).perform()

#3rd approach for left click
act.click(cart).perform()
time.sleep(5)







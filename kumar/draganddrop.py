import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demo.guru99.com/test/drag_drop.html")
#driver.maximize_window()

src=driver.find_element(By.XPATH,"(//a[@class='button button-orange'])[2]")
des=driver.find_element(By.XPATH,"(//div[@class='ui-widget-content'])[3]")
act=ActionChains(driver)

act.drag_and_drop(src,des).perform()
time.sleep(3)



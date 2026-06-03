import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
wait=WebDriverWait(driver,5)

element=wait.until(EC.visibility_of_element_located((By.XPATH,"//span[ text()='Create new account']")))
element.click()
time.sleep(3)



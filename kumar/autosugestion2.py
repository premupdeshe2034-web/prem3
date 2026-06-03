import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.google.com/")
driver.maximize_window()
time.sleep(3)

searchbox = driver.find_element(By.XPATH, "//textarea[@id='APjFqb']")
searchbox.send_keys("redmi")
time.sleep(3)

searchbox.send_keys(Keys.ARROW_DOWN)
searchbox.send_keys(Keys.ARROW_DOWN)
searchbox.send_keys(Keys.ARROW_DOWN)

time.sleep(2)

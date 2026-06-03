import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demo.guru99.com/test/delete_customer.php")

driver.maximize_window()
time.sleep(5)

#login btn the main page
driver.find_element(By.XPATH,"//input[@name='cusid']").send_keys("12345")
time.sleep(4)

#alert  popup
driver.find_element(By.XPATH,'//input[@name="submit"]').click()
time.sleep(4)

#clk on ok btn
driver.switch_to.alert.accept()
time.sleep(5)

#clk on cancel btn
driver.switch_to.alert.dismiss()

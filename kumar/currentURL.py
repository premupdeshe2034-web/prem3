import time
from selenium import webdriver

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
acturl=driver.current_url
print(acturl)
print(driver.current_url)
time.sleep(3)
# driver.quit()


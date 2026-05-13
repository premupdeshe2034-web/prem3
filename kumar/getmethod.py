# import time
# from selenium import webdriver
#
# d=webdriver.Chrome()
# d.get("https://www.facebook.com/")
# time.sleep(10)


import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# This automatically downloads the CORRECT driver version for your Chrome
service_obj = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service_obj)

print("Attempting to open Facebook...")
driver.get("https://www.facebook.com/")

print("Title is: " + driver.title)
time.sleep(10)
driver.quit()

import time
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get(" https://www.google.com/")
driver.maximize_window()


driver.find_element(By.XPATH,"//textarea[@id='APjFqb']").send_keys("redmi")
time.sleep(3)
alloptionadress=driver.find_elements(By.XPATH,"(//ul [@class='G43f7e'])[1]/li//div[@class='wM6W7d']")

expected="redmi note 15"
for i in alloptionadress:
  #  acttext=i.text
    print(i.text)
#ul is parent tag
#li is child  tag to findout the webelememt of autosuggestion


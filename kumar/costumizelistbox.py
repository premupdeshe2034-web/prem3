
import time
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/reg/?entry_point=login&next=")
driver.maximize_window()


month=driver.find_element(By.XPATH," //div[@class='xwoeoq x1s9qjmn x71vvrb x7gj0x1 x167l43f x11lwdb5 xfxe0gy x1szzd0g xh2argp x13fuv20 x18b5jzi x1q0q8m5 x1t7ytsu x178xt8z x1lun4ml xso031l xpilrb4 x9f619 x78zum5 xozqiw3 xcvrjo4 x1qughib x6ikm8r x10wlt62 xz9dl7a xsag5q8 xf7dkkf xv54qhq x1n2onr6 xh8yej3 x1ja2u2z xggcdpo xzxmhi2 x1bhcc0k x1poa18a']")

act=ActionChains(driver)

act.click(month).perform()
#1st approach
# act.send_keys(Keys.ARROW_DOWN).perform()
#
# time.sleep(3)
# act.send_keys(Keys.ARROW_DOWN).perform()
#
# time.sleep(4)
# act.send_keys(Keys.ENTER).perform()
#
# time.sleep(3)

#2nd approach
for i in range(4):
    act.send_keys(Keys.ARROW_DOWN).perform()
    time.sleep(2)



import time
from selenium import webdriver

d=webdriver.Chrome()
# d.get("https://www.google.com/")
d.get("https://www.youtube.com/watch?v=pvwD3Y3P19k&list=RDpvwD3Y3P19k&start_radio=1")
time.sleep(10)
d.quit()


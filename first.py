from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

chrome_options = Options()   
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://www.facebook.com/r.php?")
driver.maximize_window()
time.sleep(5)

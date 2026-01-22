from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver=Chrome
driver.get("https://www.facebook.com/r.php?")
driver.maximize_window()

wait = WebDriverWait(driver, 20)
element = wait.until(EC.visibility_of_element_located((By.NAME, "firstname")))
element.send_keys("Liladhar")
element = wait.until(EC.visibility_of_element_located((By.NAME, "lastname")))
element.send_keys("K.C.")
driver.find_element(By.LINK_TEXT, "Already have an account").click()

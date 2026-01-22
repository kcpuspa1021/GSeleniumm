from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select 
from selenium.webdriver.common.keys import Keys # added for enter key
import time
chrome_options=Options()
driver=Chrome(options=chrome_options)
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()


driver.find_element(By.XPATH, '//input[@type="text"]').send_keys("Puspa")
driver.find_element(By.ID, "lastName").send_keys("KC")
driver.find_element(By.ID, "userEmail").send_keys("puspa@gmail.com")
driver.find_element(By.XPATH, "//label[text()='Female']").click()
driver.find_element(By.ID, "userNumber").send_keys("9810950596")

driver.find_element(By.ID, "dateOfBirthInput").click()
driver.find_element(By.CLASS_NAME, "react-datepicker__year-select").send_keys("2002")
driver.find_element(By.CLASS_NAME, "react-datepicker__month-select").send_keys("January")
driver.find_element(By.XPATH, "//div[text()='12']").click()

sub = driver.find_element(By.ID, "subjectInput")
sub.send_keys("Management")
sub.send_keys(Keys.ENTER)

driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-1']").click() 
#driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-2']").click()  
#driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-3']").click()

#checkbox1 = driver.find_element(By.ID, "hobbies-checkbox-1")
#driver.execute_script("argument[0].click();", checkbox1)
#print("Is sport selected:", checkbox1.is_selected())

#checkbox2 = driver.find_element(By.ID, "hobbies-checkbox-2")
#driver.execute_script("argument[0].click();", checkbox2)
#print("Is reading selected:", checkbox2.is_selected())

#checkbox3 = driver.find_element(By.ID, "hobbies-checkbox-3")
#driver.execute_script("argument[0].click();", checkbox3)
#print("Is music selected:", checkbox3.is_selected())
#driver.find_element(By.XPATH,"//label[text()='Music']


driver.find_element(By.ID, "uploadPicture").send_keys("C:\\Users\\DELL\\Pictures\\Camera Roll\\test.png")

driver.find_element(By.ID, "currentAddress").send_keys("Ghorahi, Dang")


driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()




time.sleep(30)
driver.quit()

from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)
driver.get("https://www.shine.com/registration/")
driver.maximize_window()
sleep(2)

file=driver.find_element(By.XPATH,"//input[@type='file']").send_keys(r"C:\Users\Harshita Yadav\OneDrive\Desktop\New folder (4)\imp\Resume.pdf")

driver.quit()
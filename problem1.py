from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By

from time import sleep
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

driver.get("https://www.prokabaddi.com/")
driver.maximize_window()
driver.implicitly_wait(10)

driver.find_element(By.XPATH, "//a[contains(@href,'standings')]").click()
sleep(2)
row = driver.find_element(By.XPATH,"//p[contains(text(),'Jaipur Pink Panthers')]/../../../..")

matches = row.find_element(By.XPATH, ".//div[3]").text
won = row.find_element(By.XPATH, ".//div[4]").text
lost = row.find_element(By.XPATH, ".//div[5]").text
diff = row.find_element(By.XPATH, ".//div[6]").text
points = row.find_element(By.XPATH, ".//div[8]").text

print("Matches Played:", matches)
print("Won:", won)
print("Lost:", lost)
print("Score Difference:", diff)
print("Points:", points)

driver.quit()
from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
o = ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

driver.get("https://www.saucedemo.com/")
driver.maximize_window()
wait = WebDriverWait(driver, 10)

username=wait.until(EC.element_to_be_clickable((By.ID, "user-name"))).send_keys("standard_user")
passwd=wait.until(EC.element_to_be_clickable((By.ID, "password"))).send_keys("secret_sauce")
login=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#login-button"))).click()

title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
print("Title:", title.text)

products=wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
prices=wait.until(EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item_price")))
print("Product Names:")
for name in products:
    print(name.text)

print("Product Prices:")
for price in prices:
    print(price.text)
add_cart=wait.until(EC.visibility_of_all_elements_located((By.XPATH, "//button[text()='Add to cart']")))
add_cart[0].click()
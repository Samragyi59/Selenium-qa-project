from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start browser
driver = webdriver.Chrome()

try:
    # Open demo login page
    driver.get("https://the-internet.herokuapp.com/login")

    wait = WebDriverWait(driver, 10)

    # Enter username
    username_input = wait.until(
        EC.visibility_of_element_located((By.ID, "username"))
    )
    username_input.send_keys("tomsmith")

    # Enter password
    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys("SuperSecretPassword!")

    # Click login button
    login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    login_button.click()

    # Verify successful login
    success_message = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    if "You logged into a secure area!" in success_message.text:
        print("Login test passed ✅")
    else:
        print("Login test failed ❌")

except Exception as e:
    print("Error occurred:", e)

finally:
    # Close browser
    driver.quit()
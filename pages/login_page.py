import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def login(self, username, password):
        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        ).send_keys(username)

        time.sleep(1)

        self.driver.find_element(
            *self.PASSWORD
        ).send_keys(password)

        time.sleep(1)

        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

        self.wait.until(
            EC.url_contains("inventory.html")
        )

        time.sleep(3)

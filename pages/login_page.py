from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def navigate(self):
        self.driver.get("https://the-internet.herokuapp.com/login")

    def enter_username(self, username):
        self.driver.find_element(By.ID, "username").send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_login(self):
        self.driver.find_element(
            By.CSS_SELECTOR,
            "button[type='submit']"
        ).click()

    def is_login_successful(self):

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "flash"))
        )

        flash_message = self.driver.find_element(
            By.ID,
            "flash"
        ).text

        return "You logged into a secure area!" in flash_message
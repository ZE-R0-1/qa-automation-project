from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message-container")

    def open(self):
        self.driver.get(self.URL)

    def enter_username(self, username):
        self.find(self.USERNAME).send_keys(username)

    def enter_password(self, password):
        self.find(self.PASSWORD).send_keys(password)

    def click_login(self):
        self.find_clickable(self.LOGIN_BUTTON).click()

    def get_error_message(self):
        return self.find(self.ERROR_MESSAGE).text

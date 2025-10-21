from selenium.common import NoSuchElementException

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import os


class LoginPage(BasePage):
    USERNAME = (By.NAME, "USER_LOGIN")
    PASSWORD = (By.NAME, "USER_PASSWORD")
    SUBMIT = (By.CLASS_NAME, "login-btn")

    def login(self, username, password) -> None:
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).send_keys(password)
        self.find(self.SUBMIT).click()

    def open(self) -> None:
        self.driver.get(os.getenv("TEST_SERVER_URL"))

    def is_logged_in(self) -> bool:
        try:
            return self.find((By.ID, "user-name")).is_displayed()
        except NoSuchElementException:
            return False

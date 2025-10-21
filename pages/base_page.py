from selenium.webdriver.chrome.webdriver import WebDriver
from dotenv import load_dotenv
import os


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

        load_dotenv()

    def find(self, locator):
        return self.driver.find_element(*locator)

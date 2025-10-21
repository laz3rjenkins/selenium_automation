from pages.login_page import LoginPage
from selenium.webdriver.chrome.webdriver import WebDriver
import allure
import os


class TestLogin:

    @allure.description("Тест авторизации в лимсе.")
    def test_login_successful(self, driver: WebDriver):
        page = LoginPage(driver)
        page.open()
        page.login(os.getenv("ADMIN_USERNAME"), os.getenv("ADMIN_PASSWORD"))
        assert page.is_logged_in()

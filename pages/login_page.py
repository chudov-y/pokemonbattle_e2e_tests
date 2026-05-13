import os

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = f"{BasePage.BASE_URL}/login"
    TITLE = 'Битва Покемонов'

    LOGIN_INPUT = (By.ID, 'k_email')
    PASSWORD_INPUT = (By.ID, 'k_password')
    LOGIN_BUTTON = (By.CLASS_NAME, 'k_form_send_auth')

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.open(self.URL)

    def login(self, user: str=None, pwd: str=None):
        self.driver.find_element(*self.LOGIN_INPUT).send_keys(user or os.getenv("LOGIN"))
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(pwd or os.getenv("PASSWORD"))
        self.driver.find_element(*self.LOGIN_BUTTON).click()
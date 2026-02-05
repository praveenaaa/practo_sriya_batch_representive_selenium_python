from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

class LoginPage:
    SIGN_IN = (By.NAME, "Practo login")
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CLASS_NAME, "practo-btn")
    USERNAME_ERROR = (By.ID, "usernameErrorBlock")

    def __init__(self, driver):
        self.driver = driver

    def open_login(self):
        self.driver.find_element(*self.SIGN_IN).click()

    def login_invalid(self, user, pwd):
        self.driver.find_element(*self.USERNAME).send_keys(user)
        self.driver.find_element(*self.PASSWORD).send_keys(pwd)
        self.driver.find_element(*self.LOGIN_BTN).click()
        return self.driver.find_element(*self.USERNAME_ERROR).text

    def login_valid(self, user, pwd):
        actions = ActionChains(self.driver)
        field = self.driver.find_element(*self.USERNAME)
        actions.double_click(field).send_keys(Keys.DELETE).send_keys(user).perform()
        self.driver.find_element(*self.PASSWORD).send_keys(pwd)
        self.driver.find_element(*self.LOGIN_BTN).click()

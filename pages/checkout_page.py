from selenium.webdriver.common.by import By

class CheckoutPage:
    NAME = (By.CSS_SELECTOR, 'input[data-aid="patient-name"]')
    AGE = (By.CSS_SELECTOR, 'input[data-aid="patient-age"]')
    FEMALE = (By.CSS_SELECTOR, '[data-aid="patient-gender-selected-FEMALE"]')
    EMAIL = (By.CSS_SELECTOR, "input[data-aid='patient-email']")
    CONTINUE = (By.CSS_SELECTOR, 'input[data-aid="order-continue-button"]')

    def __init__(self, driver):
        self.driver = driver

    def enter_details(self, name, age, email):
        self.driver.find_element(*self.NAME).send_keys(name)
        self.driver.find_element(*self.AGE).send_keys(age)
        self.driver.find_element(*self.FEMALE).click()
        self.driver.find_element(*self.EMAIL).send_keys(email)

    def continue_checkout(self):
        self.driver.find_element(*self.CONTINUE).click()

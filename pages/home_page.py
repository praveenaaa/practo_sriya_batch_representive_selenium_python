from selenium.webdriver.common.by import By

class HomePage:
    LAB_TESTS = (By.LINK_TEXT, "Lab Tests")

    def __init__(self, driver):
        self.driver = driver

    def go_to_lab_tests(self):
        self.driver.find_element(*self.LAB_TESTS).click()

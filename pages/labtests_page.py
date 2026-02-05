from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

class LabTestsPage:
    CITY = (By.XPATH, '//input[@placeholder="Search for city"]')
    SEARCH = (By.ID, "omniSearch")
    ADD = (By.XPATH, "//div[normalize-space()='ADD TO CART']")
    REMOVE = (By.XPATH, "//div[normalize-space()='REMOVE']")
    PROCEED = (By.XPATH, "//div[normalize-space()='Proceed to Checkout']")

    def __init__(self, driver):
        self.driver = driver

    def select_city(self, city):
        self.driver.find_element(*self.CITY).send_keys(city)
        self.driver.find_element(By.XPATH, f"//div[normalize-space()='{city}']").click()

    def search_issue(self, issue):
        actions = ActionChains(self.driver)
        box = self.driver.find_element(*self.SEARCH)
        actions.double_click(box).send_keys(Keys.DELETE).send_keys(issue).send_keys(Keys.ENTER).perform()

    def add_to_cart(self): self.driver.find_element(*self.ADD).click()
    def remove_from_cart(self): self.driver.find_element(*self.REMOVE).click()
    def proceed_checkout(self): self.driver.find_element(*self.PROCEED).click()

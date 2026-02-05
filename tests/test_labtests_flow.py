import allure
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.labtests_page import LabTestsPage
from pages.checkout_page import CheckoutPage
from utils.excel_reader import read_test_data
from utils.config_reader import get_config
from utils.logger import get_logger

logger = get_logger()

@allure.feature("Practo Lab Flow")
def test_practo_lab_flow(driver):
    data = read_test_data(get_config("excel_path"))

    login = LoginPage(driver)
    home = HomePage(driver)
    lab = LabTestsPage(driver)
    checkout = CheckoutPage(driver)

    # login.open_login()
    # login.login_invalid(data["wrong_username"], data["password"])
    # login.login_valid(data["username"], data["password"])

    home.go_to_lab_tests()
    lab.select_city(data["location"])
    # lab.search_issue(data["health_issue"])
    lab.search_issue(data["health_issue1"])

    lab.add_to_cart()
    # lab.remove_from_cart()
    # lab.add_to_cart()
    # lab.proceed_checkout()
    #
    # checkout.enter_details(data["patient_name"], data["patient_age"], data["wrong_email"])
    # checkout.continue_checkout()

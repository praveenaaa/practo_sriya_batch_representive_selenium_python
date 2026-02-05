import pytest
import allure
from utils.driver_factory import get_driver
from utils.config_reader import get_config
from utils.screenshot import take_screenshot

@pytest.fixture(scope="function")
def driver():
    driver = get_driver(get_config("browser"))
    driver.get(get_config("base_url"))
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            path = take_screenshot(driver, item.name)
            allure.attach.file(path, name="Failure Screenshot",
                               attachment_type=allure.attachment_type.PNG)

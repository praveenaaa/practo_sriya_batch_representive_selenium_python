from selenium import webdriver

def get_driver(browser):
    if browser.lower() == "chrome":
        driver = webdriver.Chrome()
    elif browser.lower() == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError("Unsupported browser")

    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver

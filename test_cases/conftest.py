import os
import time
import allure
import pytest
import selenium.webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium import webdriver
from utilities.common_ops import get_json_data, get_timestamp
from utilities.manage_pages import ManagePages

# Global variables
driver = None
action = None


@pytest.fixture(scope='class')
def init_web_driver(request):
    """
    Web Driver fixture for AdamChoi football data extraction
    Supports Chrome and Firefox browsers
    """
    edriver = get_web_driver()
    globals()['driver'] = edriver  # No event listener for simplicity
    driver = globals()['driver']
    driver.maximize_window()
    driver.implicitly_wait(int(get_json_data('environment', 'wait_time')))
    driver.get(get_json_data('environment', 'base_url'))

    request.cls.driver = driver
    globals()['action'] = ActionChains(driver)
    request.cls.action = globals()['action']

    ManagePages.init_adamchoi_page()

    yield
    driver.quit()


def get_web_driver():
    """
    Get web driver - defaults to Chrome for simplicity
    """
    return get_chrome()


def get_chrome():
    """Chrome driver setup"""
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_argument("--start-maximized")
    chrome_driver = selenium.webdriver.Chrome(
        service=webdriver.chrome.service.Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    return chrome_driver


def get_firefox():
    """Firefox driver setup"""
    firefox_options = webdriver.FirefoxOptions()
    ff_driver = webdriver.Firefox(
        service=webdriver.firefox.service.Service(GeckoDriverManager().install()),
        options=firefox_options
    )
    return ff_driver


def pytest_exception_interact(node, call, report):
    """
    Capture screenshot on test failure
    """
    if report.failed:
        if globals()['driver'] is not None:
            image = get_json_data('environment', 'screenshot_path') + 'screen_' + str(get_timestamp()) + '.png'
            globals()['driver'].get_screenshot_as_file(image)
            allure.attach.file(image, attachment_type=allure.attachment_type.PNG)
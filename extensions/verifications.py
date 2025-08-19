import allure
from selenium.webdriver.remote.webelement import WebElement


class Verifications:
    @staticmethod
    @allure.step('verify ACTUAL result is equal to EXPECTED result')
    def verify_equals(actual, expected):
        assert actual == expected, f'Verify Equals Failed, Actual: {actual} is not equal to Expected: {expected}'

    @staticmethod
    @allure.step('verify that element is displayed')
    def is_displayed(elem: WebElement):
        assert elem.is_displayed(), f'Verify is Displayed Failed, Element: {elem.text} is not Displayed'

    @staticmethod
    @allure.step('verify minimum data count')
    def verify_minimum_count(actual_count: int, minimum_expected: int, data_type: str = "items"):
        assert actual_count >= minimum_expected, f'Insufficient {data_type}! Expected at least {minimum_expected}, but got {actual_count}'

    @staticmethod
    @allure.step('verify data structure completeness')
    def verify_data_structure(data_dict: dict, required_fields: list):
        for field in required_fields:
            assert field in data_dict, f'Missing required field: {field} in data structure'
            assert data_dict[field] is not None, f'Field {field} cannot be None'
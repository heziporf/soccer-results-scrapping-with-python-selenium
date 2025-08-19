import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import Select
import test_cases.conftest as conf


class UiActions:
    @staticmethod
    @allure.step('click on element')
    def click(elem: WebElement):
        elem.click()

    @staticmethod
    @allure.step('select dropdown by text')
    def select_by_text(elem: WebElement, text: str):
        select = Select(elem)
        select.select_by_visible_text(text)

    @staticmethod
    @allure.step('select dropdown by index')
    def select_by_index(elem: WebElement, index: int):
        select = Select(elem)
        select.select_by_index(index)

    @staticmethod
    @allure.step('get element text')
    def get_text(elem: WebElement) -> str:
        return elem.text
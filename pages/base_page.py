"""基础页面：封装所有页面通用的操作与显式等待。
页面对象继承本类，用显式等待替代 time.sleep，降低 flaky。"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.config import EXPLICIT_WAIT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    def open(self, url):
        """打开指定网址。"""
        self.driver.get(url)

    def find(self, locator):
        """等待元素出现并返回（显式等待 presence）。"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator):
        """等待元素可点击并返回。"""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        """等待可点击后点击。"""
        self.find_clickable(locator).click()

    def input_text(self, locator, text):
        """清空后输入文本。"""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """等待元素可见后读取文本。"""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    def is_visible(self, locator):
        """元素是否在超时内可见。"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    @property
    def title(self):
        return self.driver.title

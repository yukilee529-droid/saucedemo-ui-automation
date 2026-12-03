"""登录页面对象：集中管理登录页定位器与操作。"""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):
    # 定位器（集中管理，页面变化只改这里）
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def load(self):
        """打开登录页。"""
        self.open(BASE_URL)

    def login(self, username, password):
        """输入账号密码并点击登录。"""
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_text(self):
        """读取登录失败的错误提示文本。"""
        return self.get_text(self.ERROR_MESSAGE)

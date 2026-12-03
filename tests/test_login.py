"""登录功能测试：正向登录、锁定用户、空字段校验。"""
import pytest

from pages.login_page import LoginPage
from config.config import USERS


@pytest.mark.smoke
def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.load()
    username, password = USERS["standard"]
    login_page.login(username, password)
    # 登录成功后应跳转到商品列表页
    assert "inventory.html" in driver.current_url


@pytest.mark.regression
def test_locked_user_login_failed(driver):
    login_page = LoginPage(driver)
    login_page.load()
    username, password = USERS["locked"]
    login_page.login(username, password)
    assert "locked out" in login_page.get_error_text().lower()


@pytest.mark.regression
def test_empty_credentials_show_error(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("", "")
    assert "username is required" in login_page.get_error_text().lower()

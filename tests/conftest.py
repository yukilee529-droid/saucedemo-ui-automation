"""Pytest 公共夹具：浏览器生命周期与失败截图。"""
import os
import pytest
from selenium import webdriver

from config.config import BROWSER, HEADLESS


@pytest.fixture
def driver():
    """启动浏览器，用例结束后自动退出。"""
    if BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例失败时自动截图到 screenshots/。"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            path = os.path.join("screenshots", f"{item.name}.png")
            driver.save_screenshot(path)

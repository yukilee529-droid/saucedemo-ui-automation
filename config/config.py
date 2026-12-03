"""全局配置：URL、浏览器、超时与测试账号。
敏感/环境相关值可用环境变量覆盖，避免硬编码。"""
import os

# 被测站点
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

# 浏览器：chrome / firefox / headless
BROWSER = os.getenv("BROWSER", "chrome")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

# 显式等待默认超时（秒）
IMPLICIT_WAIT = 0
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))

# SauceDemo 内置测试账号
USERS = {
    "standard": ("standard_user", "secret_sauce"),
    "locked": ("locked_out_user", "secret_sauce"),
    "problem": ("problem_user", "secret_sauce"),
    "performance": ("performance_glitch_user", "secret_sauce"),
}

# SauceDemo Web UI Automation Framework

基于 **Python + Selenium + Pytest** 的 Web UI 自动化测试框架，采用 **Page Object Model（POM）** 分层设计，对公开练习站点 [SauceDemo](https://www.saucedemo.com) 的登录、商品、购物车与结账流程进行端到端自动化验证。

## 技术栈

- **语言**：Python 3
- **UI 自动化**：Selenium WebDriver 4
- **测试框架**：Pytest
- **报告**：pytest-html
- **版本管理**：Git

## 项目结构

```
saucedemo-ui-automation/
├── config/          # 全局配置（URL、浏览器、超时、账号），支持环境变量覆盖
├── pages/           # 页面对象层（POM）
│   ├── base_page.py    # 基础页面：封装显式等待与通用操作
│   └── login_page.py   # 登录页：定位器与业务操作
├── tests/           # 测试用例层
│   ├── conftest.py     # 浏览器 fixture、失败自动截图
│   └── test_login.py   # 登录相关用例
├── utils/           # 工具函数（持续扩展）
├── reports/         # HTML 测试报告（运行后生成）
└── screenshots/     # 失败截图（自动生成）
```

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行全部用例
pytest

# 3. 只跑冒烟用例
pytest -m smoke

# 4. 无头模式运行（CI 环境）
HEADLESS=true pytest
```

## 设计亮点

- **POM 分层**：定位器与测试逻辑解耦，页面变更只需修改对应 Page 类，用例可复用、易维护。
- **显式等待**：统一使用 `WebDriverWait` + `expected_conditions`，杜绝 `time.sleep`，显著降低 flaky（不稳定）用例。
- **失败自动截图**：通过 pytest hook 在用例失败时自动保存截图，便于快速定位问题。
- **配置化**：URL、浏览器、超时、账号集中管理，支持环境变量切换，无硬编码。
- **用例标记**：通过 `smoke` / `regression` 标记按需筛选执行。

## 测试场景

- 标准用户登录成功并跳转商品页
- 锁定用户登录被拒并提示错误
- 空账号密码提交的前端校验

## 后续规划（Roadmap）

- [ ] 商品列表、购物车、结账流程的 Page 类与端到端用例
- [ ] 数据驱动（YAML / 参数化）
- [ ] 接入 GitHub Actions 实现 CI 自动执行
- [ ] 扩展 Playwright 实现并与 Selenium 对比

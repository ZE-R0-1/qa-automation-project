import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    parser.addoption("--keep-open", action="store_true", default=False)
    parser.addoption("--headless", action="store_true", default=False)

@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    
    keep_open = request.config.getoption("--keep-open")
    if not keep_open:
        driver.quit()

# 테스트가 실패하면 스크린샷과 페이지 HTML을 reports/ 폴더에 남긴다.
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            import os
            os.makedirs("reports", exist_ok=True)
            driver.save_screenshot(f"reports/{item.name}.png")
            with open(f"reports/{item.name}.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)

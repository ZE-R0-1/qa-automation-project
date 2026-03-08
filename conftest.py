import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--keep-open", action="store_true", default=False)

@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)
    yield driver
    keep_open = request.config.getoption("--keep-open")
    if not keep_open:
        driver.quit()
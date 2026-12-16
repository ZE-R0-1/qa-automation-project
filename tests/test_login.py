import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage

# 정상 로그인 테스트
@pytest.mark.smoke
def test_login_success(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("standard_user")
    page.enter_password("secret_sauce")
    page.click_login()
    assert WebDriverWait(driver, 10).until(EC.url_contains("inventory")), "로그인 성공 후 인벤토리 페이지로 이동해야 함"

# 잘못된 비밀번호 테스트
def test_login_wrong_password(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("standard_user")
    page.enter_password("wrong_password")
    page.click_login()
    error = page.get_error_message()
    assert "Epic sadface" in error, "오류 메시지가 표시되어야 함"

# 아이디 비워두고 로그인 테스트
def test_login_empty_username(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("")
    page.enter_password("secret_sauce")
    page.click_login()
    error = page.get_error_message()
    assert "Username is required" in error, "아이디 필수 입력 오류 메시지가 표시되어야 함"
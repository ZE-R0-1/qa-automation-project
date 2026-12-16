from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """모든 페이지 객체가 쓰는 공통 대기 기능.

    드라이버 전체에 거는 암묵적 대기(implicitly_wait) 대신,
    필요한 곳에서만 "무엇을 기다리는지" 분명하게 적는 명시적 대기를 쓴다.
    암묵적 대기를 걸어 두면 "요소가 없어야 정상"인 확인에서도 매번 끝까지 기다려 느려진다.
    """

    TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    def find(self, locator):
        """요소가 화면에 보일 때까지 기다렸다가 돌려준다."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        """요소를 누를 수 있을 때까지 기다렸다가 돌려준다."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all(self, locator):
        """요소가 하나 이상 나타날 때까지 기다렸다가 전부 돌려준다."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def count_now(self, locator):
        """기다리지 않고 지금 화면에 있는 개수를 센다."""
        return len(self.driver.find_elements(*locator))

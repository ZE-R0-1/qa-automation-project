from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = (By.CLASS_NAME, "cart_button")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEM)

    def remove_first_item(self):
        wait = WebDriverWait(self.driver, 15)
        # 장바구니 화면이 다 그려져서 제거 버튼을 누를 수 있을 때까지 기다린다.
        button = wait.until(EC.element_to_be_clickable(self.REMOVE_BUTTON))
        before = len(self.get_cart_items())
        button.click()
        # 클릭 직후에는 화면이 아직 갱신되지 않았을 수 있으므로,
        # 장바구니 상품 수가 줄어들 때까지 기다린다.
        wait.until(lambda d: len(d.find_elements(*self.CART_ITEM)) < before)

    def get_cart_item_names(self):
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAME)]

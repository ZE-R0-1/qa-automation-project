from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ADD_BUTTON = (By.CLASS_NAME, "btn_inventory")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def get_product_names(self):
        return [item.text for item in self.find_all(self.ITEM_NAME)]

    def add_first_item_to_cart(self):
        self.find_clickable(self.ADD_BUTTON).click()

    def get_cart_count(self):
        return self.find(self.CART_BADGE).text

    def go_to_cart(self):
        self.find_clickable(self.CART_LINK).click()

from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver

    def get_cart_items(self):
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        return items

    def remove_first_item(self):
        self.driver.find_element(By.CLASS_NAME, "cart_button").click()

    def get_cart_item_names(self):
        names = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
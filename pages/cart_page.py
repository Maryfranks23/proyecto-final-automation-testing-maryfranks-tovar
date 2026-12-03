"""Pagina del carrito de compras de saucedemo.com."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def is_loaded(self):
        return "cart.html" in self.current_url

    def get_item_names(self):
        if not self.is_visible(self.CART_ITEMS, timeout=2):
            return []
        return [element.text for element in self.find_all(self.ITEM_NAMES)]

    def remove_product(self, product_name):
        self.logger.info("Quitando del carrito: %s", product_name)
        button_id = "remove-" + product_name.lower().replace(" ", "-")
        self.click((By.ID, button_id))

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url("checkout-step-one.html")

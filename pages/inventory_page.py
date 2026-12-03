"""Pagina de productos (inventario) de saucedemo.com."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ITEM_IMAGES = (By.CSS_SELECTOR, ".inventory_item img")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        return "inventory.html" in self.current_url and self.get_title() == "Products"

    def get_title(self):
        return self.get_text(self.PAGE_TITLE)

    def get_product_count(self):
        return len(self.find_all(self.INVENTORY_ITEMS))

    def get_product_names(self):
        return [element.text for element in self.find_all(self.ITEM_NAMES)]

    def get_product_prices(self):
        """Devuelve los precios como float (el sitio los muestra como '$29.99')."""
        return [float(element.text.replace("$", "")) for element in self.find_all(self.ITEM_PRICES)]

    def get_product_image_sources(self):
        return [element.get_attribute("src") for element in self.find_all(self.ITEM_IMAGES)]

    def sort_by(self, option_value):
        """Ordena los productos. Valores: az, za, lohi, hilo."""
        self.logger.info("Ordenando productos por '%s'", option_value)
        Select(self.find(self.SORT_SELECT)).select_by_value(option_value)

    def add_product_to_cart(self, product_name):
        """Agrega un producto por su nombre visible (ej. 'Sauce Labs Backpack')."""
        self.logger.info("Agregando al carrito: %s", product_name)
        # El boton de cada producto tiene id add-to-cart-<nombre-en-minusculas-con-guiones>
        button_id = "add-to-cart-" + product_name.lower().replace(" ", "-")
        self.click((By.ID, button_id))

    def get_cart_count(self):
        """Cantidad que muestra el icono del carrito (0 si no hay badge)."""
        if not self.is_visible(self.CART_BADGE, timeout=1):
            return 0
        return int(self.get_text(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("cart.html")

    def logout(self):
        self.logger.info("Cerrando sesion")
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)

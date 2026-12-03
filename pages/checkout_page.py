"""Paginas del checkout de saucedemo.com (datos, resumen y confirmacion)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Paso 1: datos del comprador
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # Paso 2: resumen de la compra
    SUMMARY_ITEMS = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")

    # Paso 3: confirmacion
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_customer_info(self, first_name, last_name, postal_code):
        self.logger.info("Completando datos: %s %s (%s)", first_name, last_name, postal_code)
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def get_summary_items(self):
        return [element.text for element in self.find_all(self.SUMMARY_ITEMS)]

    def get_subtotal(self):
        """Lee 'Item total: $39.98' y devuelve 39.98."""
        return float(self.get_text(self.SUBTOTAL_LABEL).split("$")[1])

    def finish(self):
        self.logger.info("Confirmando la compra")
        self.click(self.FINISH_BUTTON)

    def get_confirmation_message(self):
        return self.get_text(self.COMPLETE_HEADER)

"""Pruebas del checkout (Historia HU-04): flujo completo de compra.

Los productos y datos del comprador vienen de data/checkout_data.json.
"""
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_json

CHECKOUT_DATA = load_json("checkout_data.json")
VALID_PURCHASES = CHECKOUT_DATA["compras_validas"]
INCOMPLETE_DATA = CHECKOUT_DATA["datos_incompletos"]

CONFIRMATION_MESSAGE = "Thank you for your order!"


def _go_to_checkout_with(driver, products):
    """Agrega los productos al carrito y entra al checkout."""
    inventory_page = InventoryPage(driver)
    for product in products:
        inventory_page.add_product_to_cart(product)
    inventory_page.go_to_cart()
    CartPage(driver).go_to_checkout()


@pytest.mark.ui
@pytest.mark.parametrize("data", VALID_PURCHASES, ids=[d["case_id"] for d in VALID_PURCHASES])
def test_checkout_completo(logged_in_driver, data):
    """TC-UI-08: login -> productos -> carrito -> datos -> resumen -> compra confirmada."""
    inventory_page = InventoryPage(logged_in_driver)
    names = inventory_page.get_product_names()
    prices = inventory_page.get_product_prices()
    expected_subtotal = round(sum(prices[names.index(p)] for p in data["products"]), 2)

    _go_to_checkout_with(logged_in_driver, data["products"])
    checkout_page = CheckoutPage(logged_in_driver)
    checkout_page.fill_customer_info(data["first_name"], data["last_name"], data["postal_code"])

    assert sorted(checkout_page.get_summary_items()) == sorted(data["products"])
    assert checkout_page.get_subtotal() == expected_subtotal

    checkout_page.finish()

    assert checkout_page.get_confirmation_message() == CONFIRMATION_MESSAGE
    assert InventoryPage(logged_in_driver).get_cart_count() == 0, "El carrito no se vacio"


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("data", INCOMPLETE_DATA, ids=[d["case_id"] for d in INCOMPLETE_DATA])
def test_checkout_con_datos_incompletos(logged_in_driver, data):
    """TC-UI-09: sin un dato obligatorio no se puede avanzar y se indica cual falta."""
    _go_to_checkout_with(logged_in_driver, ["Sauce Labs Backpack"])
    checkout_page = CheckoutPage(logged_in_driver)

    checkout_page.fill_customer_info(data["first_name"], data["last_name"], data["postal_code"])

    assert checkout_page.get_error_message() == data["expected_error"]
    assert "checkout-step-one.html" in checkout_page.current_url


@pytest.mark.ui
@pytest.mark.xfail(reason="DEF-02: con problem_user el campo Last Name no acepta texto", strict=True)
def test_checkout_con_problem_user(driver):
    """TC-UI-11: problem_user tambien puede completar sus datos (defecto conocido)."""
    LoginPage(driver).load().login("problem_user", "secret_sauce")
    _go_to_checkout_with(driver, ["Sauce Labs Backpack"])
    checkout_page = CheckoutPage(driver)

    checkout_page.fill_customer_info("Ana", "Perez", "1425")

    assert "checkout-step-two.html" in checkout_page.current_url, checkout_page.get_error_message()

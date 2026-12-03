"""Pruebas del carrito de compras (Historia HU-03)."""
import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

PRODUCTS = ["Sauce Labs Backpack", "Sauce Labs Fleece Jacket"]


@pytest.mark.ui
def test_agregar_productos_al_carrito(logged_in_driver):
    """TC-UI-06: los productos agregados suman en el icono y aparecen en el carrito."""
    inventory_page = InventoryPage(logged_in_driver)

    for expected_count, product in enumerate(PRODUCTS, start=1):
        inventory_page.add_product_to_cart(product)
        assert inventory_page.get_cart_count() == expected_count

    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    assert cart_page.is_loaded()
    assert sorted(cart_page.get_item_names()) == sorted(PRODUCTS)


@pytest.mark.ui
def test_quitar_producto_del_carrito(logged_in_driver):
    """TC-UI-07: al quitar un producto desaparece del carrito y baja el contador."""
    inventory_page = InventoryPage(logged_in_driver)
    for product in PRODUCTS:
        inventory_page.add_product_to_cart(product)
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.remove_product(PRODUCTS[0])

    assert cart_page.get_item_names() == [PRODUCTS[1]]
    assert InventoryPage(logged_in_driver).get_cart_count() == 1

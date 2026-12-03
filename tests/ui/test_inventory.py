"""Pruebas del catalogo de productos (Historia HU-02)."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

EXPECTED_PRODUCT_COUNT = 6

# (valor del selector, funcion que obtiene la lista, si el orden es descendente)
SORT_CASES = [
    pytest.param("az", "names", False, id="nombre_A_a_Z"),
    pytest.param("za", "names", True, id="nombre_Z_a_A"),
    pytest.param("lohi", "prices", False, id="precio_menor_a_mayor"),
    pytest.param("hilo", "prices", True, id="precio_mayor_a_menor"),
]


def _get_values(page, field):
    return page.get_product_names() if field == "names" else page.get_product_prices()


@pytest.mark.ui
def test_catalogo_muestra_todos_los_productos(logged_in_driver):
    """TC-UI-04: el catalogo lista los 6 productos con nombre y precio."""
    inventory_page = InventoryPage(logged_in_driver)

    names = inventory_page.get_product_names()
    prices = inventory_page.get_product_prices()

    assert len(names) == EXPECTED_PRODUCT_COUNT
    assert all(name.strip() for name in names), "Hay productos sin nombre"
    assert all(price > 0 for price in prices), "Hay productos sin precio valido"


@pytest.mark.ui
@pytest.mark.parametrize("option, field, descending", SORT_CASES)
def test_ordenar_productos(logged_in_driver, option, field, descending):
    """TC-UI-05: cada opcion del selector ordena el catalogo correctamente."""
    inventory_page = InventoryPage(logged_in_driver)

    inventory_page.sort_by(option)

    values = _get_values(inventory_page, field)
    assert values == sorted(values, reverse=descending), f"Orden incorrecto: {values}"


@pytest.mark.ui
@pytest.mark.xfail(reason="DEF-01: con problem_user el ordenamiento no cambia el orden", strict=True)
def test_ordenar_con_problem_user(driver):
    """TC-UI-10: el ordenamiento tambien funciona para problem_user (defecto conocido)."""
    LoginPage(driver).load().login("problem_user", "secret_sauce")
    inventory_page = InventoryPage(driver)

    inventory_page.sort_by("za")

    names = inventory_page.get_product_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.ui
@pytest.mark.xfail(reason="DEF-03: con problem_user todos los productos muestran la misma imagen", strict=True)
def test_imagenes_de_productos_con_problem_user(driver):
    """TC-UI-12: cada producto muestra su propia imagen (defecto conocido)."""
    LoginPage(driver).load().login("problem_user", "secret_sauce")
    inventory_page = InventoryPage(driver)

    image_sources = inventory_page.get_product_image_sources()

    assert len(set(image_sources)) == EXPECTED_PRODUCT_COUNT, "Hay productos con la misma imagen"

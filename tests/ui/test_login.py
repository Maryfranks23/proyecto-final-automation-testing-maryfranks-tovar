"""Pruebas de login y logout (Historia HU-01).

Los usuarios y resultados esperados vienen de data/login_data.csv.
"""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_csv

LOGIN_DATA = load_csv("login_data.csv")
VALID_LOGINS = [row for row in LOGIN_DATA if row["expected_result"] == "success"]
INVALID_LOGINS = [row for row in LOGIN_DATA if row["expected_result"] == "error"]


@pytest.mark.ui
@pytest.mark.parametrize("data", VALID_LOGINS, ids=[row["case_id"] for row in VALID_LOGINS])
def test_login_exitoso(driver, data):
    """TC-UI-01: un usuario valido entra a la pagina de productos."""
    login_page = LoginPage(driver).load()

    login_page.login(data["username"], data["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded(), "No se redirigio a la pagina de productos"
    assert inventory_page.get_product_count() > 0, "La pagina de productos esta vacia"


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("data", INVALID_LOGINS, ids=[row["case_id"] for row in INVALID_LOGINS])
def test_login_invalido_muestra_error(driver, data):
    """TC-UI-02: credenciales invalidas o vacias muestran el mensaje de error correcto."""
    login_page = LoginPage(driver).load()

    login_page.login(data["username"], data["password"])

    assert login_page.is_error_displayed(), "No aparecio el mensaje de error"
    assert login_page.get_error_message() == data["expected_error"]
    assert "inventory.html" not in login_page.current_url, "No deberia haber ingresado"


@pytest.mark.ui
def test_logout_vuelve_al_login(logged_in_driver):
    """TC-UI-03: al cerrar sesion se vuelve al login y no se puede volver atras."""
    InventoryPage(logged_in_driver).logout()

    login_page = LoginPage(logged_in_driver)
    assert login_page.is_visible(LoginPage.LOGIN_BUTTON), "No se mostro la pantalla de login"

    # Intentar entrar directo a productos sin sesion debe dar error
    login_page.open(login_page.current_url + "inventory.html")
    assert login_page.is_error_displayed()
    assert "You can only access '/inventory.html' when you are logged in" in login_page.get_error_message()

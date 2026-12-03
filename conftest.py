"""Fixtures y hooks compartidos por todas las pruebas.

- driver: un navegador nuevo por test (los tests no dependen entre si).
- logged_in_driver: navegador ya logueado con standard_user.
- api_client: cliente HTTP para las pruebas de API.
- Hook de reporte: si un test de UI falla, guarda una captura y la incrusta
  en el reporte HTML.
"""
import base64

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.api_client import ApiClient
from utils.config import BASE_URL, BROWSER, HEADLESS
from utils.driver_factory import create_driver
from utils.logger import get_logger
from utils.screenshot import take_screenshot

logger = get_logger("conftest")

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


# ---------------------------------------------------------------- fixtures UI

@pytest.fixture
def driver(request):
    """Abre un navegador antes del test y lo cierra al terminar, falle o no."""
    logger.info("===== Inicio: %s =====", request.node.name)
    web_driver = create_driver()
    yield web_driver
    web_driver.quit()
    logger.info("===== Fin: %s =====", request.node.name)


@pytest.fixture
def logged_in_driver(driver):
    """Navegador logueado con el usuario estandar, parado en la pagina de productos."""
    login_page = LoginPage(driver).load()
    login_page.login(VALID_USER, VALID_PASSWORD)
    assert InventoryPage(driver).is_loaded(), "No se pudo iniciar sesion en la precondicion"
    return driver


# --------------------------------------------------------------- fixtures API

@pytest.fixture
def api_client(request):
    logger.info("===== Inicio: %s =====", request.node.name)
    client = ApiClient()
    yield client
    client.close()
    logger.info("===== Fin: %s =====", request.node.name)


# ------------------------------------------------- captura en tests fallidos

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Despues de cada fase del test: si fallo y usaba navegador, saca captura."""
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    web_driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
    if web_driver is None:
        logger.error("Fallo el test de API %s: %s", item.name, call.excinfo.value)
        return

    path = take_screenshot(web_driver, item.name)

    # Se incrusta la imagen en el HTML (base64) para que el reporte sea un solo archivo
    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html is not None:
        encoded = base64.b64encode(path.read_bytes()).decode()
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(encoded, name=path.name))
        extras.append(pytest_html.extras.text(str(path), name="Ruta de la captura"))
        report.extras = extras


# ------------------------------------------------------ personalizar reporte

def pytest_html_report_title(report):
    report.title = "Reporte de pruebas automatizadas - Proyecto Final"


def pytest_configure(config):
    # Datos que se muestran en la seccion "Environment" del reporte HTML
    if hasattr(config, "stash"):
        try:
            from pytest_metadata.plugin import metadata_key
            config.stash[metadata_key]["Sitio UI"] = BASE_URL
            config.stash[metadata_key]["Navegador"] = f"{BROWSER} (headless={HEADLESS})"
        except ImportError:
            pass

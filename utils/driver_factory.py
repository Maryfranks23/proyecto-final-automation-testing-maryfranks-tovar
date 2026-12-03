"""Creacion del WebDriver segun el navegador configurado.

Selenium 4 incluye Selenium Manager, que descarga el driver correcto
(chromedriver, msedgedriver, geckodriver) automaticamente.
"""
from selenium import webdriver

from utils.config import BROWSER, HEADLESS
from utils.logger import get_logger

logger = get_logger(__name__)

# Preferencias de Chrome/Edge para que no aparezca el aviso de
# "contrasena filtrada" al loguearse en saucedemo, que tapa la pagina.
_CHROMIUM_PREFS = {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
}


def _chromium_options(options):
    options.add_argument("--window-size=1366,768")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("prefs", _CHROMIUM_PREFS)
    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    return options


def create_driver():
    """Crea y devuelve un WebDriver listo para usar."""
    logger.info("Iniciando navegador '%s' (headless=%s)", BROWSER, HEADLESS)

    if BROWSER == "chrome":
        driver = webdriver.Chrome(options=_chromium_options(webdriver.ChromeOptions()))
    elif BROWSER == "edge":
        driver = webdriver.Edge(options=_chromium_options(webdriver.EdgeOptions()))
    elif BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1366, 768)
    else:
        raise ValueError(f"Navegador no soportado: {BROWSER}")

    return driver

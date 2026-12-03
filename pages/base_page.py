"""Clase base del Page Object Model.

Concentra las interacciones genericas con Selenium (esperas explicitas,
clicks, escritura, lectura de texto). Las paginas concretas heredan de aca y
solo definen sus localizadores y las acciones de negocio.
"""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import EXPLICIT_WAIT
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url):
        self.logger.info("Abriendo %s", url)
        self.driver.get(url)

    def find(self, locator):
        """Espera a que el elemento sea visible y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Espera a que haya al menos un elemento y devuelve todos."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.logger.debug("Click en %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        self.logger.debug("Escribiendo '%s' en %s", text, locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator, timeout=3):
        """True si el elemento aparece dentro del timeout, False si no."""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    @property
    def current_url(self):
        return self.driver.current_url

"""Clase base del Page Object Model.

Concentra las interacciones genericas con Selenium (esperas explicitas,
clicks, escritura, lectura de texto). Las paginas concretas heredan de aca y
solo definen sus localizadores y las acciones de negocio.
"""
from selenium.common.exceptions import StaleElementReferenceException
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

    def click(self, locator, attempts=3):
        """Click con reintento.

        Sauce Demo es una app React: a veces redibuja la pagina justo despues
        de cargarla y el elemento encontrado queda "stale" (ya no existe en el
        DOM). En ese caso se vuelve a buscar y se reintenta.
        """
        self.logger.debug("Click en %s", locator)
        for attempt in range(1, attempts + 1):
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except StaleElementReferenceException:
                self.logger.warning("Elemento stale en %s (intento %d de %d)", locator, attempt, attempts)
                if attempt == attempts:
                    raise

    def type_text(self, locator, text):
        self.logger.debug("Escribiendo '%s' en %s", text, locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def wait_for_url(self, fragment):
        """Espera a que la URL contenga el fragmento (despues de navegar).

        Evita usar elementos de la pagina anterior: por ejemplo, el boton
        "Remove" existe en productos y en el carrito con el mismo id.
        """
        self.wait.until(EC.url_contains(fragment))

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

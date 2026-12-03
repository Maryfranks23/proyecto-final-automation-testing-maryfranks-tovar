"""Capturas de pantalla para las pruebas que fallan."""
import re
from datetime import datetime

from utils.config import SCREENSHOTS_DIR
from utils.logger import get_logger

logger = get_logger(__name__)


def take_screenshot(driver, test_name):
    """Guarda una captura con nombre <test>_<fecha-hora>.png y devuelve la ruta.

    Ejemplo: screenshots/test_login_exitoso_standard_user_20261203_154512.png
    """
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    # Los tests parametrizados traen corchetes y simbolos: se reemplazan por "_"
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", test_name).strip("_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SCREENSHOTS_DIR / f"{safe_name}_{timestamp}.png"

    driver.save_screenshot(str(path))
    logger.error("Test fallido. Captura guardada en %s", path)
    return path

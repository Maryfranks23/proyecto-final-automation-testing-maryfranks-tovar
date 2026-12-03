"""Sistema de logging del framework.

Cada ejecucion escribe en logs/ejecucion_<fecha-hora>.log con nivel DEBUG
(todo el detalle para depurar). En consola pytest muestra el nivel INFO
(configurado en pytest.ini con log_cli).
"""
import logging
from datetime import datetime

from utils.config import LOGS_DIR

_LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
_log_file = None


def _get_log_file():
    """Crea (una sola vez por ejecucion) el archivo de log con fecha y hora."""
    global _log_file
    if _log_file is None:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        _log_file = LOGS_DIR / f"ejecucion_{timestamp}.log"
    return _log_file


def get_logger(name):
    """Devuelve un logger con nombre que escribe al archivo de la ejecucion."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not any(isinstance(h, logging.FileHandler) for h in logger.handlers):
        file_handler = logging.FileHandler(_get_log_file(), encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(logging.Formatter(_LOG_FORMAT))
        logger.addHandler(file_handler)

    return logger

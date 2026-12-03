"""Configuracion central del framework.

Todos los valores se pueden sobrescribir con variables de entorno, asi el mismo
codigo corre en la maquina local y en GitHub Actions sin cambios.
"""
import os
from pathlib import Path

# Carpeta raiz del proyecto (un nivel arriba de utils/)
ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"
SCREENSHOTS_DIR = ROOT_DIR / "screenshots"
LOGS_DIR = ROOT_DIR / "logs"
REPORTS_DIR = ROOT_DIR / "reports"

# Sitio bajo prueba (UI) y API publica
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

# Navegador: chrome | edge | firefox. HEADLESS=true para correr sin ventana (CI).
BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

# Tiempos de espera en segundos
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "15"))

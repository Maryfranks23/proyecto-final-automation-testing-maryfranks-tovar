"""Cliente HTTP reutilizable para las pruebas de API.

Envuelve requests.Session: arma la URL completa, aplica un timeout y deja en
el log cada peticion y respuesta, para poder depurar sin agregar prints.
"""
import requests

from utils.config import API_BASE_URL, API_TIMEOUT
from utils.logger import get_logger

logger = get_logger(__name__)


class ApiClient:
    def __init__(self, base_url=API_BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json; charset=UTF-8"})

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info("%s %s", method, url)
        if "json" in kwargs:
            logger.debug("Body enviado: %s", kwargs["json"])

        response = self.session.request(method, url, timeout=API_TIMEOUT, **kwargs)

        logger.info("Respuesta %s en %.0f ms", response.status_code,
                    response.elapsed.total_seconds() * 1000)
        logger.debug("Body recibido: %s", response.text[:500])
        return response

    def get(self, endpoint, params=None):
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint, payload):
        return self._request("POST", endpoint, json=payload)

    def put(self, endpoint, payload):
        return self._request("PUT", endpoint, json=payload)

    def delete(self, endpoint):
        return self._request("DELETE", endpoint)

    def close(self):
        self.session.close()

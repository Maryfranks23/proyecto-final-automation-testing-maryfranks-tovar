"""Test de demostracion que falla a proposito.

Sirve para mostrar la captura automatica de pantalla y como se ve un test
fallido en el reporte HTML. Por defecto se saltea; para ejecutarlo:

    DEMO_FALLA=true pytest tests/ui/test_demo_falla.py      (Linux/Mac)
    $env:DEMO_FALLA="true"; pytest tests/ui/test_demo_falla.py   (PowerShell)
"""
import os

import pytest

from pages.inventory_page import InventoryPage

DEMO_ENABLED = os.getenv("DEMO_FALLA", "false").lower() == "true"


@pytest.mark.ui
@pytest.mark.skipif(not DEMO_ENABLED, reason="Demo de captura: activar con DEMO_FALLA=true")
def test_demo_falla_genera_captura(logged_in_driver):
    """Espera un titulo que no existe para forzar la falla."""
    assert InventoryPage(logged_in_driver).get_title() == "Productos"

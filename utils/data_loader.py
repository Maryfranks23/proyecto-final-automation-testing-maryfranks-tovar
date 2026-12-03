"""Lectura de datos de prueba desde fuentes externas (CSV y JSON).

Los tests no tienen datos "hardcodeados": los leen de la carpeta data/ y los
usan con @pytest.mark.parametrize. Para sumar un caso nuevo alcanza con agregar
una fila al CSV o un objeto al JSON.
"""
import csv
import json

from utils.config import DATA_DIR


def load_csv(file_name):
    """Lee un CSV con encabezado y devuelve una lista de diccionarios."""
    with open(DATA_DIR / file_name, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load_json(file_name):
    """Lee un archivo JSON y devuelve su contenido."""
    with open(DATA_DIR / file_name, encoding="utf-8") as file:
        return json.load(file)

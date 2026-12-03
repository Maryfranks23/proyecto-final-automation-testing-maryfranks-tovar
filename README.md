# Proyecto Final — Framework de Automatización de Pruebas

![Pruebas automatizadas](https://github.com/marygfranks23/proyecto-final-automation-testing-maryfranks-tovar/actions/workflows/tests.yml/badge.svg)

## Propósito

Framework de automatización de pruebas en Python que cubre:

- **Pruebas de UI** sobre la tienda de práctica [Sauce Demo](https://www.saucedemo.com) con Selenium WebDriver: login, catálogo, carrito y compra completa, incluidos escenarios negativos.
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com) con Requests: GET, POST, PUT y DELETE, validación de códigos de estado y estructura JSON, y un flujo de peticiones encadenadas.
- **Reportes** HTML con capturas de pantalla automáticas de las pruebas fallidas, y **logs** detallados de cada ejecución.
- **Documentación de QA**: requerimientos, casos de prueba, gestión de defectos, matriz de trazabilidad y reporte de ejecución (carpeta [`docs/`](docs)).

## Tecnologías utilizadas

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje del framework |
| Pytest | Ejecución de pruebas, fixtures y parametrización |
| Selenium WebDriver 4 | Automatización del navegador (Selenium Manager descarga el driver solo) |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML |
| logging (librería estándar) | Registro de la ejecución |
| Git + GitHub | Control de versiones |
| GitHub Actions | Ejecución automática en cada push (CI) |

## Estructura del proyecto

```
proyecto-final-automation-testing-maryfranks-tovar/
├── .github/workflows/tests.yml   # CI: corre las pruebas en cada push y guarda los reportes
├── data/                         # Datos de prueba externos
│   ├── login_data.csv            #   usuarios y resultados esperados del login
│   ├── checkout_data.json        #   compras y datos incompletos del checkout
│   └── api_data.json             #   posts a crear, usuarios y recursos inexistentes
├── docs/                         # Documentación de QA
│   ├── 01-requerimientos.md      #   épicas, historias de usuario y criterios de aceptación
│   ├── 02-casos-de-prueba.md     #   casos de prueba diseñados
│   ├── 03-defectos.md            #   registro de defectos con severidad y prioridad
│   └── 04-reportes.md            #   matriz de trazabilidad y reporte de ejecución
├── pages/                        # Page Object Model: una clase por página
│   ├── base_page.py              #   acciones genéricas (esperas, click, escribir)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                       # Pruebas de interfaz (Selenium)
│   └── api/                      # Pruebas de API (Requests)
├── utils/
│   ├── config.py                 # URLs, navegador, tiempos (configurables por variable de entorno)
│   ├── driver_factory.py         # Crea el navegador (Chrome, Edge o Firefox)
│   ├── api_client.py             # Cliente HTTP que registra cada petición en el log
│   ├── data_loader.py            # Lee CSV y JSON de data/
│   ├── logger.py                 # Configuración del logging
│   └── screenshot.py             # Capturas con nombre de test y fecha/hora
├── conftest.py                   # Fixtures y captura automática al fallar
├── pytest.ini                    # Configuración de Pytest y del reporte
└── requirements.txt
```

Las pruebas no interactúan directamente con Selenium: llaman a métodos de las páginas (`LoginPage.login(...)`, `InventoryPage.add_product_to_cart(...)`). Si cambia la página, se corrige el Page Object y los tests quedan igual. Cada test abre su propio navegador, así la falla de uno no afecta a los demás.

## Cómo instalar las dependencias

Requisitos: Python 3.10 o superior, Git y Google Chrome.

```bash
git clone https://github.com/marygfranks23/proyecto-final-automation-testing-maryfranks-tovar.git
cd proyecto-final-automation-testing-maryfranks-tovar

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / Mac
source .venv/bin/activate

pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

```bash
pytest                      # todas las pruebas
pytest -m ui                # solo UI
pytest -m api               # solo API
pytest -m negativo          # solo escenarios negativos
pytest tests/ui/test_login.py   # un archivo
```

Opciones por variable de entorno:

| Variable | Valores | Por defecto |
|---|---|---|
| `HEADLESS` | `true` corre sin abrir ventanas | `false` |
| `BROWSER` | `chrome`, `edge`, `firefox` | `chrome` |
| `DEMO_FALLA` | `true` ejecuta un test que falla a propósito para ver la captura en el reporte | `false` |

```powershell
# PowerShell
$env:HEADLESS="true"; pytest
```
```bash
# Linux / Mac
HEADLESS=true pytest
```

## Cómo interpretar los reportes

Después de cada ejecución se generan (no se suben al repositorio):

**`reports/reporte.html`** — abrirlo con el navegador.
- Arriba: el resumen con la cantidad de tests por estado y la duración total, y el entorno (Python, plataforma, sitio, navegador).
- La tabla lista cada test con su estado y duración; se puede filtrar por estado con las casillas.
- Estados:
  - **Passed**: cumplió todo lo esperado.
  - **Failed**: algo no se cumplió. Al expandir la fila se ve el error, el log del test y, si es de UI, la **captura de pantalla** del momento de la falla.
  - **XFailed** (falla esperada): el test detecta un defecto ya registrado en [`docs/03-defectos.md`](docs/03-defectos.md). El motivo indica el ID del defecto. No rompe la ejecución.
  - **Skipped**: no se ejecutó (por ejemplo, el test de demostración).
- Los tests parametrizados muestran entre corchetes el dato usado, por ejemplo `test_login_invalido_muestra_error[bloqueado]`.

**`screenshots/`** — una imagen por cada test de UI fallido: `<nombre_del_test>_<AAAAMMDD>_<HHMMSS>.png`.

**`logs/ejecucion_<AAAAMMDD>_<HHMMSS>.log`** — el paso a paso de toda la ejecución con nivel DEBUG: páginas abiertas, datos escritos, clicks, peticiones a la API con su código de respuesta y tiempo, y la ruta de cada captura. Es lo primero que conviene mirar para depurar una falla.

**En GitHub Actions**, cada ejecución guarda el reporte, las capturas y los logs como artefacto `resultados-pruebas`, descargable desde la pestaña *Actions* del repositorio.

## Resultados

La última ejecución está resumida en [`docs/04-reportes.md`](docs/04-reportes.md): 34 pruebas pasaron, 3 detectan defectos conocidos del sitio (marcadas `xfail`) y 1 de demostración se saltea.

## Autora

Maryfranks Tovar

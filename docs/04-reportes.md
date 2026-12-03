# 4. Reportes

## Matriz de trazabilidad

Relaciona cada requerimiento con los casos que lo prueban y su resultado en la última ejecución. Un requerimiento sin caso de prueba sería un hueco de cobertura: en este proyecto todos los criterios de aceptación tienen al menos uno.

| Épica | Historia | Criterio | Caso(s) de prueba | Resultado | Defecto |
|---|---|---|---|---|---|
| EP-01 | HU-01 | CA-01.1 Login válido | TC-UI-01 (3 usuarios) | ✅ Pasó | — |
| EP-01 | HU-01 | CA-01.2 Credenciales incorrectas | TC-UI-02 (clave_incorrecta, usuario_inexistente) | ✅ Pasó | — |
| EP-01 | HU-01 | CA-01.3 Usuario bloqueado | TC-UI-02 (bloqueado) | ✅ Pasó | — |
| EP-01 | HU-01 | CA-01.4 Campos obligatorios | TC-UI-02 (usuario_vacio, clave_vacia) | ✅ Pasó | — |
| EP-01 | HU-01 | CA-01.5 Logout | TC-UI-03 | ✅ Pasó | — |
| EP-02 | HU-02 | CA-02.1 Catálogo completo | TC-UI-04, TC-UI-12 | ✅ Pasó / ❌ Falló | DEF-03 |
| EP-02 | HU-02 | CA-02.2 Ordenar | TC-UI-05 (4 órdenes), TC-UI-10 | ✅ Pasó / ❌ Falló | DEF-01 |
| EP-02 | HU-03 | CA-03.1 Contador del carrito | TC-UI-06 | ✅ Pasó | — |
| EP-02 | HU-03 | CA-03.2 Listado del carrito | TC-UI-06 | ✅ Pasó | — |
| EP-02 | HU-03 | CA-03.3 Quitar producto | TC-UI-07 | ✅ Pasó | — |
| EP-02 | HU-04 | CA-04.1 Datos obligatorios | TC-UI-09 (3 casos), TC-UI-11 | ✅ Pasó / ❌ Falló | DEF-02 |
| EP-02 | HU-04 | CA-04.2 Resumen y subtotal | TC-UI-08 (2 compras) | ✅ Pasó | — |
| EP-02 | HU-04 | CA-04.3 Confirmación | TC-UI-08 (2 compras) | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.1 GET con estructura | TC-API-01, TC-API-02, TC-API-07 | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.2 POST | TC-API-03 (2 posts) | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.3 PUT | TC-API-04 | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.4 DELETE | TC-API-05 | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.5 404 | TC-API-06 (3 recursos) | ✅ Pasó | — |
| EP-03 | HU-05 | CA-05.6 Recursos relacionados | TC-API-08 | ✅ Pasó | — |

Los casos que fallan (TC-UI-10, 11 y 12) son los que usan `problem_user`, un usuario del sitio de práctica que tiene errores a propósito. Con `standard_user` los mismos criterios pasan.

## Reporte de ejecución

| Dato | Valor |
|---|---|
| Fecha | 03/12/2026 |
| Entorno | Windows 11, Python 3.14, Chrome 158 en modo headless |
| Sitio UI / API | saucedemo.com / jsonplaceholder.typicode.com |
| Comando | `pytest` (con `HEADLESS=true`) |
| Duración total | 2 min 17 s |

### Resultados

| | UI | API | Total |
|---|---|---|---|
| Ejecuciones de tests (con parámetros) | 25 | 13 | **38** |
| ✅ Pasaron | 21 | 13 | **34** |
| ❌ Fallaron por defecto conocido (`xfail`) | 3 | 0 | **3** |
| ⏭️ Salteados (test de demostración de capturas) | 1 | 0 | **1** |
| ⚠️ Fallas inesperadas | 0 | 0 | **0** |

- **Casos de prueba diseñados:** 20 (12 de UI y 8 de API); con la parametrización se convierten en 38 ejecuciones.
- **Escenarios negativos:** TC-UI-02, TC-UI-03, TC-UI-09 y TC-API-06.
- **Defectos abiertos:** 3 (1 crítico, 1 medio, 1 bajo), detalle en [Gestión de defectos](03-defectos.md).

### Conclusión

Los flujos principales (login, catálogo, carrito, compra completa y la API) funcionan según los criterios de aceptación con el usuario estándar. El riesgo está en `problem_user`: DEF-02 impide terminar cualquier compra y debería corregirse primero (severidad crítica, prioridad alta).

### Dónde ver el detalle

Cada ejecución genera:

- `reports/reporte.html`: reporte de Pytest con cada test, su estado y duración, y la captura de pantalla de los que fallaron.
- `screenshots/`: capturas de los tests fallidos, con nombre `<test>_<fecha>_<hora>.png`.
- `logs/ejecucion_<fecha>_<hora>.log`: paso a paso de la ejecución (páginas abiertas, datos ingresados, peticiones y respuestas de la API).

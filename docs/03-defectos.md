# 3. Gestión de defectos

Los defectos encontrados se registran acá con su severidad y su prioridad, y cada uno queda cubierto por un test automatizado marcado como `xfail` (falla esperada). El `xfail` es **estricto**: si el defecto se corrige y el test empieza a pasar, Pytest lo avisa como falla, para que se actualice el registro y se quite la marca.

## Criterios de clasificación

**Severidad** (impacto técnico sobre el sistema):

| Nivel | Significado |
|---|---|
| Crítica | Bloquea una funcionalidad principal sin alternativa (no se puede comprar, no se puede ingresar) |
| Alta | Una funcionalidad importante no funciona o da resultados incorrectos |
| Media | Funciona con errores o hay una alternativa |
| Baja | Problema visual o de texto que no afecta el uso |

**Prioridad** (urgencia de corrección para el negocio): Alta (corregir ya), Media (próxima versión), Baja (cuando haya capacidad).

## Registro de defectos

| ID | Título | Severidad | Prioridad | Estado | Caso que lo detecta |
|---|---|---|---|---|---|
| DEF-01 | El ordenamiento no cambia el orden de los productos (`problem_user`) | Media | Media | Abierto | TC-UI-10 |
| DEF-02 | El apellido se escribe en el campo Nombre e impide terminar la compra (`problem_user`) | Crítica | Alta | Abierto | TC-UI-11 |
| DEF-03 | Todos los productos muestran la misma imagen (`problem_user`) | Baja | Media | Abierto | TC-UI-12 |

---

### DEF-01 — El ordenamiento no cambia el orden de los productos

- **Entorno:** https://www.saucedemo.com — Chrome, usuario `problem_user`
- **Severidad / Prioridad:** Media / Media — el catálogo se puede recorrer igual, pero la función de ordenar no sirve.
- **Pasos para reproducir:**
  1. Ingresar con `problem_user` / `secret_sauce`.
  2. En el selector de orden elegir *Name (Z to A)*.
- **Resultado esperado:** los productos quedan ordenados de la Z a la A.
- **Resultado obtenido:** el listado queda exactamente igual que antes de ordenar.
- **Evidencia:** `test_ordenar_con_problem_user` compara la lista antes y después; con `standard_user` el orden sí cambia.

### DEF-02 — El apellido se escribe en el campo Nombre e impide terminar la compra

- **Entorno:** https://www.saucedemo.com — Chrome, usuario `problem_user`
- **Severidad / Prioridad:** Crítica / Alta — el usuario no puede completar ninguna compra.
- **Pasos para reproducir:**
  1. Ingresar con `problem_user` / `secret_sauce`.
  2. Agregar *Sauce Labs Backpack* y abrir el carrito.
  3. Click en *Checkout*.
  4. Escribir "Ana" en *First Name* y "Perez" en *Last Name*.
- **Resultado esperado:** First Name = "Ana", Last Name = "Perez", y al presionar *Continue* se pasa al resumen.
- **Resultado obtenido:** First Name queda con "z" (lo tipeado en Last Name pisa el campo Nombre) y Last Name queda vacío. Al presionar *Continue* aparece *"Error: Last Name is required"*.
- **Evidencia:** `test_checkout_con_problem_user` y el log de la ejecución.

### DEF-03 — Todos los productos muestran la misma imagen

- **Entorno:** https://www.saucedemo.com — Chrome, usuario `problem_user`
- **Severidad / Prioridad:** Baja / Media — no impide comprar, pero el cliente no ve qué producto está eligiendo; es muy visible.
- **Pasos para reproducir:**
  1. Ingresar con `problem_user` / `secret_sauce`.
  2. Mirar las imágenes del catálogo.
- **Resultado esperado:** cada producto muestra su foto.
- **Resultado obtenido:** los 6 productos muestran la misma imagen (`sl-404…jpg`, una imagen de "no encontrado").
- **Evidencia:** `test_imagenes_de_productos_con_problem_user` cuenta las imágenes distintas: hay 1 en vez de 6.

## Ciclo de vida de un defecto

`Abierto` → `En corrección` → `Resuelto` → `Verificado` (el test deja de fallar y se le quita el `xfail`) → `Cerrado`. Si al verificar sigue fallando vuelve a `Abierto`.

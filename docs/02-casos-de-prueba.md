# 2. Casos de prueba

Todos los casos están automatizados. La columna **Test** indica la función de Pytest que lo ejecuta; los datos marcados como *externos* se leen de la carpeta `data/`.

Técnicas aplicadas: partición de equivalencias (usuarios válidos / inválidos / bloqueados), valores vacíos en campos obligatorios, pruebas de flujo de punta a punta y pruebas negativas.

## Casos de UI (Sauce Demo)

| ID | HU | Título | Precondición | Pasos | Datos | Resultado esperado | Tipo | Test |
|---|---|---|---|---|---|---|---|---|
| TC-UI-01 | HU-01 | Login exitoso | Estar en el login | 1. Ingresar usuario y contraseña 2. Click en Login | `login_data.csv` (3 usuarios válidos) | Se abre la página *Products* con productos | Positivo | `test_login.py::test_login_exitoso` |
| TC-UI-02 | HU-01 | Login inválido muestra error | Estar en el login | 1. Ingresar credenciales inválidas o vacías 2. Click en Login | `login_data.csv` (5 combinaciones) | Se muestra el mensaje de error esperado y no se ingresa | Negativo | `test_login.py::test_login_invalido_muestra_error` |
| TC-UI-03 | HU-01 | Logout | Sesión iniciada | 1. Abrir menú 2. Logout 3. Ir directo a `/inventory.html` | — | Vuelve al login; sin sesión no deja entrar a productos | Positivo / Negativo | `test_login.py::test_logout_vuelve_al_login` |
| TC-UI-04 | HU-02 | Catálogo completo | Sesión iniciada | 1. Ver la página de productos | — | Hay 6 productos con nombre y precio mayor a 0 | Positivo | `test_inventory.py::test_catalogo_muestra_todos_los_productos` |
| TC-UI-05 | HU-02 | Ordenar productos | Sesión iniciada | 1. Elegir una opción del selector de orden | 4 opciones (A-Z, Z-A, precio ↑, precio ↓) | La lista queda ordenada según la opción | Positivo | `test_inventory.py::test_ordenar_productos` |
| TC-UI-06 | HU-03 | Agregar al carrito | Sesión iniciada | 1. Agregar 2 productos 2. Abrir el carrito | Backpack, Fleece Jacket | El contador sube de a 1; el carrito lista ambos | Positivo | `test_cart.py::test_agregar_productos_al_carrito` |
| TC-UI-07 | HU-03 | Quitar del carrito | 2 productos en el carrito | 1. Quitar uno | — | Queda solo el otro; el contador muestra 1 | Positivo | `test_cart.py::test_quitar_producto_del_carrito` |
| TC-UI-08 | HU-04 | Compra completa | Sesión iniciada | 1. Agregar productos 2. Carrito → Checkout 3. Completar datos 4. Revisar resumen 5. Finish | `checkout_data.json` (1 y 3 productos) | Resumen y subtotal correctos; *Thank you for your order!*; carrito vacío | Positivo (E2E) | `test_checkout.py::test_checkout_completo` |
| TC-UI-09 | HU-04 | Checkout con datos incompletos | Producto en el carrito, en checkout | 1. Dejar vacío un campo obligatorio 2. Continue | `checkout_data.json` (3 casos) | Error que indica el campo faltante; no avanza | Negativo | `test_checkout.py::test_checkout_con_datos_incompletos` |
| TC-UI-10 | HU-02 | Ordenar con `problem_user` | Login con `problem_user` | 1. Ordenar Z→A | — | La lista queda ordenada Z→A | Positivo | `test_inventory.py::test_ordenar_con_problem_user` (falla: DEF-01) |
| TC-UI-11 | HU-04 | Checkout con `problem_user` | Login con `problem_user`, producto en el carrito | 1. Completar nombre, apellido y CP 2. Continue | Ana / Perez / 1425 | Pasa al resumen de compra | Positivo | `test_checkout.py::test_checkout_con_problem_user` (falla: DEF-02) |
| TC-UI-12 | HU-02 | Imágenes con `problem_user` | Login con `problem_user` | 1. Ver los productos | — | Cada producto muestra su propia imagen | Positivo | `test_inventory.py::test_imagenes_de_productos_con_problem_user` (falla: DEF-03) |

## Casos de API (JSONPlaceholder)

| ID | HU | Título | Método y endpoint | Datos | Resultado esperado | Tipo | Test |
|---|---|---|---|---|---|---|---|
| TC-API-01 | HU-05 | Obtener un post | `GET /posts/1` | — | 200, JSON con `userId`, `id`, `title`, `body` y tipos correctos | Positivo | `test_posts_api.py::test_obtener_un_post` |
| TC-API-02 | HU-05 | Listar posts | `GET /posts` | — | 200, lista de 100 posts válidos | Positivo | `test_posts_api.py::test_listar_posts` |
| TC-API-03 | HU-05 | Crear post | `POST /posts` | `api_data.json` (2 posts, uno con acentos) | 201, devuelve lo enviado con `id` 101 | Positivo | `test_posts_api.py::test_crear_post` |
| TC-API-04 | HU-05 | Actualizar post | `PUT /posts/1` | Título y cuerpo nuevos | 200, devuelve los datos nuevos | Positivo | `test_posts_api.py::test_actualizar_post` |
| TC-API-05 | HU-05 | Eliminar post | `DELETE /posts/1` | — | 200, cuerpo `{}` | Positivo | `test_posts_api.py::test_eliminar_post` |
| TC-API-06 | HU-05 | Recurso inexistente | `GET /posts/0`, `/posts/9999`, `/users/9999` | `api_data.json` | 404, cuerpo `{}` | Negativo | `test_posts_api.py::test_recurso_inexistente_devuelve_404` |
| TC-API-07 | HU-05 | Obtener usuario | `GET /users/{id}` | `api_data.json` (ids 1, 5, 10) | 200, email válido, dirección y empresa completas | Positivo | `test_users_api.py::test_obtener_usuario` |
| TC-API-08 | HU-05 | Flujo encadenado | `GET /users` → `GET /posts?userId=` → `GET /posts/{id}/comments` | Ids tomados de la respuesta anterior | Cada respuesta es 200 y pertenece al recurso pedido | Positivo (E2E) | `test_users_api.py::test_flujo_encadenado_usuario_posts_comentarios` |

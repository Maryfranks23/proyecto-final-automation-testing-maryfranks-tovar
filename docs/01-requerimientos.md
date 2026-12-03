# 1. Requerimientos

Sistemas bajo prueba:

- **Sauce Demo** (https://www.saucedemo.com): tienda online de práctica. Usuarios de prueba: `standard_user`, `problem_user`, `visual_user`, `locked_out_user`; contraseña `secret_sauce`.
- **JSONPlaceholder** (https://jsonplaceholder.typicode.com): API REST pública de prueba con posts, usuarios y comentarios.

Los requerimientos se organizan en épicas e historias de usuario. Cada historia tiene criterios de aceptación (CA) que después se cubren con casos de prueba (ver [Matriz de trazabilidad](04-reportes.md#matriz-de-trazabilidad)).

## Épicas

| Épica | Nombre | Objetivo | Historias |
|---|---|---|---|
| EP-01 | Acceso a la tienda | Que solo usuarios habilitados puedan entrar y salir de la tienda | HU-01 |
| EP-02 | Compra online | Que el cliente pueda ver productos, armar su carrito y comprar | HU-02, HU-03, HU-04 |
| EP-03 | Servicios de datos (API) | Que la API publique y gestione posts y usuarios de forma consistente | HU-05 |

## Historias de usuario

### HU-01 — Iniciar y cerrar sesión (EP-01)

**Como** cliente registrado **quiero** ingresar con mi usuario y contraseña **para** acceder a la tienda.

- **CA-01.1** Con usuario y contraseña válidos se ingresa a la página de productos.
- **CA-01.2** Con contraseña incorrecta o usuario inexistente se muestra *"Username and password do not match any user in this service"* y no se ingresa.
- **CA-01.3** Un usuario bloqueado ve *"Sorry, this user has been locked out."* y no ingresa.
- **CA-01.4** Si falta el usuario o la contraseña se indica cuál es obligatorio.
- **CA-01.5** Al cerrar sesión se vuelve al login y no se puede entrar a productos sin volver a loguearse.

### HU-02 — Ver y ordenar el catálogo (EP-02)

**Como** cliente **quiero** ver todos los productos y ordenarlos **para** encontrar lo que busco.

- **CA-02.1** El catálogo muestra los 6 productos, cada uno con nombre, precio e imagen propia.
- **CA-02.2** Se puede ordenar por nombre (A→Z, Z→A) y por precio (menor a mayor, mayor a menor).

### HU-03 — Gestionar el carrito (EP-02)

**Como** cliente **quiero** agregar y quitar productos del carrito **para** decidir qué compro.

- **CA-03.1** Al agregar un producto, el ícono del carrito suma 1.
- **CA-03.2** El carrito lista los productos agregados.
- **CA-03.3** Al quitar un producto desaparece del carrito y el contador baja.

### HU-04 — Finalizar la compra (EP-02)

**Como** cliente **quiero** completar mis datos y confirmar la compra **para** recibir mis productos.

- **CA-04.1** Nombre, apellido y código postal son obligatorios; si falta uno se indica cuál.
- **CA-04.2** El resumen muestra los productos elegidos y el subtotal igual a la suma de sus precios.
- **CA-04.3** Al confirmar se muestra *"Thank you for your order!"* y el carrito queda vacío.

### HU-05 — Consultar y gestionar datos por API (EP-03)

**Como** sistema consumidor **quiero** consultar, crear, modificar y borrar recursos **para** integrarme con la plataforma.

- **CA-05.1** `GET` de un recurso existente responde 200 con un JSON con todos sus campos y tipos correctos.
- **CA-05.2** `POST /posts` responde 201 y devuelve lo enviado con un `id` nuevo.
- **CA-05.3** `PUT /posts/{id}` responde 200 con los datos actualizados.
- **CA-05.4** `DELETE /posts/{id}` responde 200.
- **CA-05.5** Un recurso inexistente responde 404.
- **CA-05.6** Los recursos están relacionados: los posts de un usuario y los comentarios de un post se pueden obtener a partir del id del anterior.

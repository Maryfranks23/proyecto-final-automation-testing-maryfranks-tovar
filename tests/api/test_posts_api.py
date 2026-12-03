"""Pruebas de API sobre /posts de JSONPlaceholder (Historia HU-05).

JSONPlaceholder es una API publica de prueba: acepta POST, PUT y DELETE y
responde como si los aplicara, pero no guarda los cambios.
"""
import pytest

from utils.data_loader import load_json

API_DATA = load_json("api_data.json")
POSTS_TO_CREATE = API_DATA["posts_a_crear"]

POST_FIELDS = {"userId": int, "id": int, "title": str, "body": str}
TOTAL_POSTS = 100


def assert_post_structure(post):
    """Valida que el JSON tenga todos los campos de un post con su tipo."""
    for field, expected_type in POST_FIELDS.items():
        assert field in post, f"Falta el campo '{field}'"
        assert isinstance(post[field], expected_type), f"'{field}' no es {expected_type.__name__}"


@pytest.mark.api
def test_obtener_un_post(api_client):
    """TC-API-01: GET /posts/1 devuelve 200 y un post con la estructura esperada."""
    response = api_client.get("posts/1")

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")
    post = response.json()
    assert_post_structure(post)
    assert post["id"] == 1


@pytest.mark.api
def test_listar_posts(api_client):
    """TC-API-02: GET /posts devuelve los 100 posts, todos con estructura valida."""
    response = api_client.get("posts")

    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == TOTAL_POSTS
    for post in posts:
        assert_post_structure(post)


@pytest.mark.api
@pytest.mark.parametrize("payload", POSTS_TO_CREATE, ids=[p["case_id"] for p in POSTS_TO_CREATE])
def test_crear_post(api_client, payload):
    """TC-API-03: POST /posts devuelve 201 y el recurso creado con un id nuevo."""
    body = {key: value for key, value in payload.items() if key != "case_id"}

    response = api_client.post("posts", body)

    assert response.status_code == 201
    created = response.json()
    assert_post_structure(created)
    assert created["id"] == TOTAL_POSTS + 1
    for field in ("title", "body", "userId"):
        assert created[field] == body[field], f"'{field}' no coincide con lo enviado"


@pytest.mark.api
def test_actualizar_post(api_client):
    """TC-API-04: PUT /posts/1 devuelve 200 y el post con los datos nuevos."""
    body = {"id": 1, "userId": 1, "title": "Titulo actualizado", "body": "Cuerpo actualizado"}

    response = api_client.put("posts/1", body)

    assert response.status_code == 200
    assert response.json() == body


@pytest.mark.api
def test_eliminar_post(api_client):
    """TC-API-05: DELETE /posts/1 devuelve 200 y un cuerpo vacio."""
    response = api_client.delete("posts/1")

    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.api
@pytest.mark.negativo
@pytest.mark.parametrize("endpoint", API_DATA["recursos_inexistentes"])
def test_recurso_inexistente_devuelve_404(api_client, endpoint):
    """TC-API-06: pedir un recurso que no existe devuelve 404 y un objeto vacio."""
    response = api_client.get(endpoint)

    assert response.status_code == 404
    assert response.json() == {}

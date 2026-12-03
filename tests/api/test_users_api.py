"""Pruebas de API sobre /users y peticiones encadenadas (Historia HU-05)."""
import pytest

from utils.data_loader import load_json

USER_IDS = load_json("api_data.json")["usuarios_existentes"]


@pytest.mark.api
@pytest.mark.parametrize("user_id", USER_IDS)
def test_obtener_usuario(api_client, user_id):
    """TC-API-07: GET /users/{id} devuelve el usuario con datos de contacto validos."""
    response = api_client.get(f"users/{user_id}")

    assert response.status_code == 200
    user = response.json()
    assert user["id"] == user_id
    assert user["name"] and user["username"]
    assert "@" in user["email"]
    assert {"street", "city", "zipcode", "geo"} <= user["address"].keys()
    assert "name" in user["company"]


@pytest.mark.api
def test_flujo_encadenado_usuario_posts_comentarios(api_client):
    """TC-API-08: cada peticion usa datos de la respuesta anterior.

    1. Obtiene la lista de usuarios y toma el primero.
    2. Con su id busca los posts de ese usuario.
    3. Con el id del primer post busca sus comentarios.
    """
    users_response = api_client.get("users")
    assert users_response.status_code == 200
    user = users_response.json()[0]

    posts_response = api_client.get("posts", params={"userId": user["id"]})
    assert posts_response.status_code == 200
    posts = posts_response.json()
    assert posts, "El usuario no tiene posts"
    assert all(post["userId"] == user["id"] for post in posts)

    first_post = posts[0]
    comments_response = api_client.get(f"posts/{first_post['id']}/comments")
    assert comments_response.status_code == 200
    comments = comments_response.json()
    assert comments, "El post no tiene comentarios"
    assert all(comment["postId"] == first_post["id"] for comment in comments)
    assert all("@" in comment["email"] for comment in comments)

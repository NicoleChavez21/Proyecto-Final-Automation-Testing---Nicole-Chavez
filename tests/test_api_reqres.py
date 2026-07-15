import requests
from utils.logger import get_logger

logger = get_logger(__name__)

BASE_URL = "https://reqres.in/api"
HEADERS = {"x-api-key": "reqres-free-v1"}  # reqres.in requiere esta key en su tier gratuito


# ---------- Caso 1: GET - obtener un usuario existente ----------
def test_get_usuario_existente():
    logger.info("GET /users/2")
    response = requests.get(f"{BASE_URL}/users/2", headers=HEADERS)

    assert response.status_code == 200
    body = response.json()
    assert body["data"]["id"] == 2
    assert "email" in body["data"]


# ---------- Caso 2: POST - crear un recurso ----------
def test_crear_usuario():
    payload = {"name": "morpheus", "job": "leader"}
    logger.info(f"POST /users con payload: {payload}")
    response = requests.post(f"{BASE_URL}/users", json=payload, headers=HEADERS)

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "morpheus"
    assert "id" in body


# ---------- Caso 3: DELETE - eliminar un recurso ----------
def test_eliminar_usuario():
    logger.info("DELETE /users/2")
    response = requests.delete(f"{BASE_URL}/users/2", headers=HEADERS)

    assert response.status_code == 204


# ---------- Caso 4: Encadenamiento de peticiones (crear -> obtener) ----------
def test_encadenamiento_crear_y_obtener_usuario():
    payload = {"name": "trinity", "job": "hacker"}
    create_response = requests.post(f"{BASE_URL}/users", json=payload, headers=HEADERS)
    assert create_response.status_code == 201
    created_id = create_response.json()["id"]
    logger.info(f"Usuario creado con id: {created_id}")

    # reqres.in es un mock, no persiste datos reales, pero validamos
    # que el recurso "padre" quede disponible para encadenar la siguiente peticion
    get_response = requests.get(f"{BASE_URL}/users/2", headers=HEADERS)
    assert get_response.status_code == 200
    assert get_response.json()["data"]["id"] == 2


# ---------- Caso 5: Escenario de error (usuario inexistente) ----------
def test_usuario_no_encontrado():
    logger.info("GET /users/999 (no deberia existir)")
    response = requests.get(f"{BASE_URL}/users/999", headers=HEADERS)

    assert response.status_code == 404

import json
import os
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage, CheckoutPage
from utils.logger import get_logger

logger = get_logger(__name__)

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "login_data.json")
with open(DATA_PATH, encoding="utf-8") as f:
    LOGIN_DATA = json.load(f)


# ---------- Caso 1: Login valido (parametrizado con datos externos JSON) ----------
@pytest.mark.parametrize("user", LOGIN_DATA["valid_users"])
def test_login_valido(driver, user):
    logger.info(f"Ejecutando login valido para el usuario: {user['username']}")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded(), "No se cargo la pagina de inventario tras el login"


# ---------- Caso 2: Login invalido (escenario negativo, parametrizado) ----------
@pytest.mark.parametrize("user", LOGIN_DATA["invalid_users"])
def test_login_invalido(driver, user):
    logger.info(f"Ejecutando login invalido para el usuario: {user['username']}")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(user["username"], user["password"])

    assert login_page.is_error_visible(), "No se mostro el mensaje de error esperado"
    assert login_page.get_error_message() != ""


# ---------- Caso 3: Navegacion y ordenamiento de productos ----------
def test_ordenar_productos_por_precio(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.sort_by("lohi")  # precio: menor a mayor
    prices = inventory_page.get_prices()

    assert prices == sorted(prices), "Los productos no quedaron ordenados de menor a mayor precio"


# ---------- Caso 4: Añadir producto al carrito ----------
def test_agregar_producto_al_carrito(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_count() == "1", "El contador del carrito no se actualizo correctamente"


# ---------- Caso 5: Flujo completo de checkout ----------
def test_checkout_completo(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    cart_page.go_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_info("Juan", "Perez", "5500")
    checkout_page.finish_purchase()

    assert checkout_page.get_confirmation_text() == "Thank you for your order!"

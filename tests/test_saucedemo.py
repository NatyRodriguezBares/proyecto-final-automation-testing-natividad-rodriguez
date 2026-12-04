
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.InventoryPage import InventoryPage
from pages.CartPage import CartPage

def test_verificar_inventario(driver):
    inventario = InventoryPage(driver)

    assert driver.title == "Swag Labs", "El título de la página no es correcto"

    titulo = inventario.obtener_titulo()
    assert titulo == "Products", "No se muestra el título Products"



def test_productos_visibles(driver):
    inventario = InventoryPage(driver)

    cantidad = inventario.contar_productos()
    assert cantidad > 0, "No se encontraron productos visibles"

    nombre = inventario.obtener_nombre_primer_producto()
    precio = inventario.obtener_precio_primer_producto()

    print(f"Primer producto: {nombre} - Precio: {precio}")




def test_validar_interfaz(driver):
    inventario = InventoryPage(driver)

    assert inventario.menu_visible(), "El menú no está visible"
    assert inventario.filtro_visible(), "El filtro de productos no está visible"


def test_anadir_producto_al_carrito(driver):
    inventario = InventoryPage(driver)

    inventario.agregar_primer_producto()

    boton = inventario.esperar_boton_remove()

    assert boton == "Remove", "El botón no cambió a Remove"


def test_verificar_contador_carrito(driver):
    inventario = InventoryPage(driver)

    inventario.agregar_primer_producto()

    contador = inventario.obtener_contador_carrito()

    assert contador == "1", f"Se esperaba 1 producto, pero apareció {contador}"


def test_navegar_al_carrito(driver):
    inventario = InventoryPage(driver)

    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    assert "/cart.html" in driver.current_url, "No se abrió la página del carrito"


def test_comprobar_producto_en_carrito(driver):
    inventario = InventoryPage(driver)

    nombre_esperado = inventario.obtener_nombre_primer_producto()

    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    carrito = CartPage(driver)
    nombre_carrito = carrito.obtener_nombre_producto()

    assert nombre_carrito == nombre_esperado, "El producto del carrito no coincide"


def test_ordenar_productos(driver):
    inventario = InventoryPage(driver)

    inventario.ordenar_por_precio_menor_mayor()

    precios = inventario.obtener_precios()

    assert precios == sorted(precios), "Los productos no se ordenaron por precio de menor a mayor"


def test_cerrar_sesion(driver):
    inventario = InventoryPage(driver)

    inventario.abrir_menu()
    inventario.esperar_logout_visible()
    inventario.cerrar_sesion()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-button"))
    )

    assert driver.current_url == "https://www.saucedemo.com/"






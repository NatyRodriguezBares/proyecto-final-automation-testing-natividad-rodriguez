from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

        self.titulo = (By.CLASS_NAME, "title")
        self.productos = (By.CLASS_NAME, "inventory_item")
        self.nombre_producto = (By.CLASS_NAME, "inventory_item_name")
        self.precio_producto = (By.CLASS_NAME, "inventory_item_price")
        self.menu = (By.ID, "react-burger-menu-btn")
        self.filtro = (By.CLASS_NAME, "product_sort_container")
        self.carrito = (By.CLASS_NAME, "shopping_cart_link")
        self.boton_producto = (By.TAG_NAME, "button")
        self.contador_carrito = (By.CLASS_NAME, "shopping_cart_badge")
        self.logout = (By.ID, "logout_sidebar_link")
        
        
    
    def obtener_titulo(self):
        return self.driver.find_element(*self.titulo).text  

    def contar_productos(self):
        return len(self.driver.find_elements(*self.productos))

    def obtener_nombre_primer_producto(self):
        productos = self.driver.find_elements(*self.productos)
        return productos[0].find_element(*self.nombre_producto).text

    def obtener_precio_primer_producto(self):
        productos = self.driver.find_elements(*self.productos)
        return productos[0].find_element(*self.precio_producto).text

    def menu_visible(self):
        return self.driver.find_element(*self.menu).is_displayed()

    def filtro_visible(self):
        return self.driver.find_element(*self.filtro).is_displayed()
    
    def agregar_primer_producto(self):
        productos = self.driver.find_elements(*self.productos)
        productos[0].find_element(*self.boton_producto).click()

    def obtener_contador_carrito(self):
        return self.driver.find_element(*self.contador_carrito).text

    def ir_al_carrito(self):
        self.driver.find_element(*self.carrito).click()

    def ordenar_por_precio_menor_mayor(self):
        filtro = self.driver.find_element(*self.filtro)
        filtro.click()
        filtro.find_element(By.CSS_SELECTOR, "option[value='lohi']").click()

    def obtener_precios(self):
        precios = self.driver.find_elements(*self.precio_producto)
        return [float(precio.text.replace("$", "")) for precio in precios]

    def abrir_menu(self):
        self.driver.find_element(*self.menu).click()

    def cerrar_sesion(self):
        self.driver.find_element(*self.logout).click()

    def esperar_boton_remove(self):
        productos = self.driver.find_elements(*self.productos)
        boton = productos[0].find_element(*self.boton_producto)

        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".inventory_item button"), "Remove"
            )
        )

        return boton.text

    def esperar_logout_visible(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.logout)
        )
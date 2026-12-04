from selenium.webdriver.common.by import By


class CartPage:
    def __init__(self, driver):
        self.driver = driver

        self.nombre_producto = (By.CLASS_NAME, "inventory_item_name")

    def obtener_nombre_producto(self):
        return self.driver.find_element(*self.nombre_producto).text
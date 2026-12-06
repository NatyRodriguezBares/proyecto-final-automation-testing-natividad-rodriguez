import pytest
from pathlib import Path
import csv
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from data.datos import datos_login

from pages.LoginPage import LoginPage

RUTA_CSV = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "usuarios.csv"
)

def leer_datos_csv():
    datos = []

    with open(RUTA_CSV, mode='r', encoding='utf-8', newline='') as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            usuario = fila['usuario']
            password = fila['password']

            datos.append((usuario, password))

    return datos

RUTA_JSON = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "usuarios.json"
)

def leer_datos_json():
    datos = []

    with open(RUTA_JSON, mode='r', encoding='utf-8') as archivo:
        lector = json.load(archivo)

        for fila in lector:
            usuario = fila['usuario']
            password = fila['password']

            datos.append((usuario, password))

    return datos

@pytest.fixture(scope='function')
def driver():
    service = Service(ChromeDriverManager().install())
    options = Options()

    options.add_argument('--lang=es')
    driver = webdriver.Chrome(service=service, options=options)


    driver.implicitly_wait(10)

    yield driver 

    driver.quit()


@pytest.mark.parametrize("usuario,password,login_exitoso", datos_login)
def test_01_login(driver, usuario, password, login_exitoso):

    login = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login.hacer_login(usuario, password)

    if login_exitoso:
        WebDriverWait(driver, 10).until(
            EC.url_contains("inventory.html")
        )
        assert "/inventory.html" in driver.current_url

    else:
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error-message-container"))
        )
        assert "Epic sadface" in error.text

@pytest.mark.parametrize("usuario,password", leer_datos_csv())
def test_login_desde_csv(driver, usuario, password):

    login = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login.hacer_login(usuario, password)

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    assert "/inventory.html" in driver.current_url

@pytest.mark.parametrize("usuario,password", leer_datos_json())
def test_login_desde_json(driver, usuario, password):

    login = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login.hacer_login(usuario, password)

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    assert "/inventory.html" in driver.current_url
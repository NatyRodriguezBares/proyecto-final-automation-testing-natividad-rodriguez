import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from data.datos import datos_login

from pages.LoginPage import LoginPage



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
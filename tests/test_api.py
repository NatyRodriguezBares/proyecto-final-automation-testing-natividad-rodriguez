import requests

def test_obtener_usuario():
    respuesta = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=15 )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["id"] == 1
    assert "name" in datos
    assert "email" in datos

def test_crear_usuario():
    nuevo_usuario = {
        "name": "Natividad",
        "username": "naty",
        "email": "naty@test.com"
    }

    respuesta = requests.post(
        "https://jsonplaceholder.typicode.com/users",
        json=nuevo_usuario, timeout=15 
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["name"] == "Natividad"
    assert datos["username"] == "naty"
    assert datos["email"] == "naty@test.com"
    assert "id" in datos

def test_eliminar_usuario():
    respuesta = requests.delete(
        "https://jsonplaceholder.typicode.com/users/1", timeout=15 
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == {}

def test_usuario_inexistente():
    respuesta = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=15
    )

    assert respuesta.status_code == 404
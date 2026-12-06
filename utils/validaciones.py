def validacion(respuesta, status_code):
    assert respuesta.status_code == status_code, (
        f"Se esperaba el código HTTP: {status_code}, "
        f"pero se recibió {respuesta.status_code}"
    )
# Automatización de pruebas — SauceDemo y JSONPlaceholder

Suite de pruebas automatizadas para validar los flujos principales de [SauceDemo](https://www.saucedemo.com/) en el navegador y cubrir operaciones básicas de API contra JSONPlaceholder.
git status

## Stack

- **Python**
- **Selenium** para automatización web
- **Pytest** para correr y organizar los tests
- **WebDriver Manager** para manejar el driver de Chrome
- **Pytest HTML** para el reporte de resultados
- **Requests** para las pruebas de API

## Estructura

- `tests/`: tests de login, inventario, carrito y API.
- `pages/`: clases bajo Page Object Model (`LoginPage`, `InventoryPage`, `CartPage`).
- `data/`: datos de prueba en CSV y JSON.
- `utils/`: utilidades, entre ellas el logger de ejecución.
- `reports/`: reporte HTML, logs y capturas de pantalla cuando falla un test.
- `requirements.txt`: dependencias del proyecto.
- `pytest.ini`: configuración de Pytest.

## Instalación

Con el repositorio clonado o descargado y una terminal abierta en la carpeta raíz:

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activarlo desde Git Bash:

```bash
source .venv/Scripts/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

Desde la carpeta raíz del proyecto:

```bash
python -m pytest -v
```

La configuración de `pytest.ini` genera el reporte HTML al terminar la ejecución.

## Casos cubiertos (21 tests)

### UI (Selenium)

- Login con distintos usuarios y cierre de sesión.
- Carga y validación de elementos del inventario.
- Ordenamiento de productos por precio.
- Agregar productos al carrito, validar el contador y revisar el contenido.
- Carga de datos desde archivos CSV y JSON.

### API (Requests)

- GET de usuario.
- POST para crear usuario.
- DELETE para eliminar usuario.
- Validación de respuesta ante un usuario inexistente.

## Reportes y logs

Al ejecutar la suite se generan:

- **Reporte HTML:** `reports/reporte.html`
- **Log:** `reports/ejecucion.log`
- **Capturas en fallos:** `reports/capturas/` (se adjuntan al reporte HTML).

## Estado

Última corrida completa: **21/21 pruebas aprobadas**.

El proyecto incluye POM, parametrización, lectura de datos externos, pruebas UI y pruebas de API.
Las pruebas de API se ejecutan mediante la librería Requests y validan las respuestas HTTP y los datos recibidos.
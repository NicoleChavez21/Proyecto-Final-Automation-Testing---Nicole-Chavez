# Framework de Automatización de Pruebas

## Propósito del proyecto
Framework de testing automatizado en Python que combina pruebas de UI (Selenium WebDriver)
y pruebas de API (Requests), aplicando el patrón Page Object Model, generación de reportes
HTML con capturas de pantalla en fallos, logging y ejecución continua vía GitHub Actions.

- **UI:** [saucedemo.com](https://www.saucedemo.com)
- **API:** [reqres.in](https://reqres.in)

## Tecnologías utilizadas
- Python 3.11
- Pytest + pytest-html
- Selenium WebDriver + webdriver-manager
- Requests
- Git / GitHub / GitHub Actions

## Estructura del proyecto
```
├── pages/          # Page Object Model (una clase por página)
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_ui_saucedemo.py   # 5 casos de UI (incluye 1 negativo)
│   └── test_api_reqres.py     # 5 casos de API (GET, POST, DELETE, encadenado, error)
├── data/
│   └── login_data.json        # datos externos para parametrización
├── utils/
│   └── logger.py              # logging a archivo y consola
├── conftest.py                # fixture del driver + screenshot automático en fallos
├── pytest.ini
├── requirements.txt
└── .github/workflows/ci.yml   # pipeline de CI
```

## ¿Cómo instalar las dependencias?
```bash
python -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## ¿Cómo ejecutar las pruebas?
```bash
# Todas las pruebas
pytest

# Solo UI
pytest tests/test_ui_saucedemo.py -v

# Solo API
pytest tests/test_api_reqres.py -v
```

## ¿Cómo interpretar los reportes generados?
- Al finalizar la ejecución se genera `reports/report.html`: un reporte autocontenido
  que muestra cada test ejecutado, su estado (passed/failed) y duración.
- Si una prueba de UI falla, se guarda automáticamente una captura de pantalla en
  `reports/screenshots/` con el nombre del test y timestamp.
- El archivo `reports/execution.log` contiene el detalle de los pasos ejecutados,
  útil para depurar fallos.

## CI/CD
Cada `push` a la rama `main` dispara el workflow `.github/workflows/ci.yml`, que instala
dependencias, ejecuta las pruebas de API y UI, y publica el reporte HTML como artefacto
descargable desde la pestaña "Actions" del repositorio.

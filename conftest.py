import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.logger import get_logger, timestamp

logger = get_logger("conftest")

SCREENSHOTS_DIR = os.path.join(os.path.dirname(__file__), "reports", "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    logger.info("Inicializando el driver de Chrome")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield drv
    logger.info("Cerrando el driver de Chrome")
    drv.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura un screenshot automaticamente cuando un test de UI falla."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            file_name = f"{item.name}_{timestamp()}.png"
            path = os.path.join(SCREENSHOTS_DIR, file_name)
            try:
                driver.save_screenshot(path)
                logger.error(f"Test fallido '{item.name}'. Screenshot guardado en {path}")
                if hasattr(report, "extra"):
                    report.extra.append({"screenshot": path})
            except Exception as e:
                logger.error(f"No se pudo guardar el screenshot: {e}")

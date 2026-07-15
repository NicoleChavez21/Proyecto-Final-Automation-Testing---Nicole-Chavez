from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    """Clase base para el Page Object Model. Todas las paginas heredan de aca."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        logger.info(f"Abriendo URL: {url}")
        self.driver.get(url)

    def find(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        return element

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        logger.info(f"Click en elemento: {locator}")
        element.click()

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
        logger.info(f"Texto '{text}' escrito en {locator}")

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator):
        try:
            return self.find(locator).is_displayed()
        except Exception:
            return False

import logging
import os
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "execution.log")


def get_logger(name: str) -> logging.Logger:
    """Devuelve un logger configurado para escribir en archivo y consola."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger  # evita handlers duplicados

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


def timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")

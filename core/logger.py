"""
Logging Manager
AI Movie Studio
"""

from pathlib import Path
import logging
from datetime import datetime


LOG_FOLDER = Path("logs")
LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / f"{datetime.now():%Y-%m-%d_%H-%M-%S}.log"


def configure_logging() -> logging.Logger:
    """
    Configure application logging.
    """

    logger = logging.getLogger("AI Movie Studio")

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if called twice
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s : %(message)s",
        "%H:%M:%S"
    )

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.info("========== AI Movie Studio Started ==========")

    return logger
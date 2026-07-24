"""
MeshAI logger factory.
"""

import logging
from logging.handlers import RotatingFileHandler

from .config import LoggingConfig
from .filters import RequestContextFilter   
from .formatters import ConsoleFormatter


def get_logger(name: str) -> logging.Logger:

    config = LoggingConfig()

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(config.LOG_LEVEL)

    formatter = ConsoleFormatter()

    if config.ENABLE_CONSOLE_LOGS:

        console = logging.StreamHandler()

        console.setFormatter(formatter)

        console.addFilter(RequestContextFilter())

        logger.addHandler(console)

    config.LOG_DIRECTORY.mkdir(
        exist_ok=True
    )

    file_handler = RotatingFileHandler(
        config.LOG_DIRECTORY / config.LOG_FILE_NAME,
        maxBytes=config.MAX_BYTES,
        backupCount=config.BACKUP_COUNT,
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
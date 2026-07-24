"""
Logging configuration for MeshAI.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LoggingConfig:
    """
    Central logging configuration.
    """

    LOG_LEVEL: str = "INFO"

    LOG_DIRECTORY: Path = Path("logs")

    LOG_FILE_NAME: str = "meshai.log"

    MAX_BYTES: int = 10 * 1024 * 1024

    BACKUP_COUNT: int = 5

    ENABLE_JSON_LOGS: bool = False

    ENABLE_CONSOLE_LOGS: bool = True
"""
Logging formatters.
"""

import logging


class ConsoleFormatter(logging.Formatter):

    FORMAT = (
        "%(asctime)s | "
        "%(levelname)-8s | "
        "%(request_id)s | "
        "%(method)s | "
        "%(endpoint)s | "
        "%(message)s"
    )

    def __init__(self):

        super().__init__(
            fmt=self.FORMAT,
            datefmt="%Y-%m-%d %H:%M:%S",
        )
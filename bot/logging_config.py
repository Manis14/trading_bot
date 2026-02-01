import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def setup_logging(
    log_level: int = logging.INFO,
    log_file: str = "bot.log",
) -> None:
    """
    Configure application-wide logging.

    Logs are written to a rotating file to prevent unlimited growth.
    """

    log_path = Path(log_file)

    logger = logging.getLogger()
    logger.setLevel(log_level)

    # ✅ Prevent adding duplicate file handlers
    if any(isinstance(h, RotatingFileHandler) for h in logger.handlers):
        return

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

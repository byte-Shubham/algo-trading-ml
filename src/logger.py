import logging
import os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

def get_logger(name, level=logging.INFO, to_console=False):
    """
    Returns a configured logger that writes to logs/<name>.log.
    Set to_console=True to also log to the console.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    log_path = os.path.join(LOG_DIR, f"{name}.log")
    file_handler = logging.FileHandler(log_path)
    formatter = logging.Formatter("%(asctime)s — %(levelname)s — %(message)s")
    file_handler.setFormatter(formatter)

    # Remove any existing handlers to avoid duplication
    if logger.hasHandlers():
        logger.handlers.clear()
    logger.addHandler(file_handler)

    if to_console:
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)

    return logger

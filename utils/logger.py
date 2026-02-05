import logging
import os

def get_logger():
    os.makedirs("reports/logs", exist_ok=True)
    logger = logging.getLogger("practo_framework")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        fh = logging.FileHandler("reports/logs/test.log")
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        fh.setFormatter(formatter)
        logger.addHandler(fh)
    return logger

import logging
from logging.handlers import RotatingFileHandler
import os

class CreativeFormatter(logging.Formatter):
    def format(self, record):
        record.msg = f"⚡ [{record.levelname}] → {record.msg}"
        return super().format(record)

def setup_rotating_logger(name: str, log_file: str, max_bytes: int = 1048576, backup_count: int = 3) -> logging.Logger:
    os.makedirs(os.path.dirname(os.path.abspath(log_file)), exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        handler = RotatingFileHandler(log_file, maxBytes=max_bytes, backupCount=backup_count)
        handler.setFormatter(CreativeFormatter('%(asctime)s %(msg)s'))
        logger.addHandler(handler)
        console = logging.StreamHandler()
        console.setFormatter(CreativeFormatter('%(msg)s'))
        logger.addHandler(console)
    return logger

system_logger = setup_rotating_logger('python_utils_61', 'logs/system.log')

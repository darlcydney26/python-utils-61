import os
import sys
import logging
from logging.handlers import RotatingFileHandler

class CreativeFormatter(logging.Formatter):
    EMOJIS = {logging.DEBUG: '\U0001f41e', logging.INFO: '\u2728', logging.WARNING: '\u26a0\ufe0f', logging.ERROR: '\U0001f4a5', logging.CRITICAL: '\ud83d\ude80'}
    def format(self, record):
        record.emoji = self.EMOJIS.get(record.levelno, '\U0001f4ac')
        return super().format(record)

def setup_logger(name='python-utils-61', log_file='app.log', level=logging.DEBUG):
    logger = logging.getLogger(name)
    logger.setLevel(level)
    if logger.hasHandlers():
        return logger
    formatter = CreativeFormatter('%(asctime)s | %(emoji)s | %(name)s | %(levelname)s | %(message)s', '%Y-%m-%d %H:%M:%S')
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    os.makedirs(os.path.dirname(os.path.abspath(log_file)), exist_ok=True)
    file_handler = RotatingFileHandler(log_file, maxBytes=1048576, backupCount=5, encoding='utf-8')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger

logger = setup_logger()

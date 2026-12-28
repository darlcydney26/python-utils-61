import logging
from logging.handlers import RotatingFileHandler
import os

class CreativeLogFormatter(logging.Formatter):
    def __init__(self, fmt=None, datefmt=None):
        super().__init__(fmt, datefmt)
        self.palette = {'DEBUG': '\033[94m', 'INFO': '\033[92m', 'WARNING': '\033[93m', 'ERROR': '\033[91m', 'CRITICAL': '\033[95m', 'RESET': '\033[0m'}

    def format(self, record):
        color = self.palette.get(record.levelname, self.palette['RESET'])
        reset = self.palette['RESET']
        record.msg = f"{color}{record.msg}{reset}"
        return super().format(record)

def setup_logger(name: str, log_file: str = 'app.log', max_bytes: int = 1048576, backup_count: int = 3) -> logging.Logger:
    os.makedirs(os.path.dirname(os.path.abspath(log_file)), exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    if not logger.handlers:
        file_handler = RotatingFileHandler(log_file, maxBytes=max_bytes, backupCount=backup_count)
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(file_formatter)
        
        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(logging.INFO)
        stream_formatter = CreativeLogFormatter('%(asctime)s [%(levelname)s] %(message)s')
        stream_handler.setFormatter(stream_formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
        
    return logger

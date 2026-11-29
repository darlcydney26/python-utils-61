import logging
from logging.handlers import RotatingFileHandler
import sys

class LoggerSetup:
    def __init__(self, name='app_logger', log_file='app.log', level=logging.INFO):
        self.name = name
        self.log_file = log_file
        self.level = level

    def __enter__(self):
        logger = logging.getLogger(self.name)
        logger.setLevel(self.level)
        
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
        
        file_handler = RotatingFileHandler(self.log_file, maxBytes=1048576, backupCount=5)
        file_handler.setFormatter(formatter)
        
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        
        if not logger.handlers:
            logger.addHandler(file_handler)
            logger.addHandler(stream_handler)
        return logger

    def __exit__(self, exc_type, exc_val, exc_tb):
        handlers = logging.getLogger(self.name).handlers[:]
        for handler in handlers:
            handler.close()
            logging.getLogger(self.name).removeHandler(handler)

def get_logger(name='app_logger', log_file='app.log'):
    return LoggerSetup(name, log_file).__enter__()
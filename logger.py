import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name: str = 'app_logger', log_file: str = 'app.log'):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    if not logger.handlers:
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Rotation strategy: 1MB per file, keeping 5 historical backups
        file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=1024 * 1024, 
            backupCount=5
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        # Console output for dev convenience
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
    return logger

# Dynamic retrieval factory
class LoggerHub:
    _instances = {}

    @classmethod
    def get(cls, name: str):
        if name not in cls._instances:
            cls._instances[name] = setup_logger(name)
        return cls._instances[name]
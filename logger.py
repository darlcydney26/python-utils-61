import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

class LoggerSetup:
    def __init__(self, name: str, log_dir: str = 'logs', max_bytes: int = 1048576, backup_count: int = 3):
        self.name = name
        self.log_dir = Path(log_dir)
        self.max_bytes = max_bytes
        self.backup_count = backup_count
        self._ensure_dir()

    def _ensure_dir(self):
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def create_logger(self) -> logging.Logger:
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.DEBUG)
        
        if not logger.handlers:
            log_file = self.log_dir / f'{self.name}.log'
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            
            file_handler = RotatingFileHandler(
                log_file, 
                maxBytes=self.max_bytes, 
                backupCount=self.backup_count
            )
            file_handler.setFormatter(formatter)
            
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            
            logger.addHandler(file_handler)
            logger.addHandler(console_handler)
            
        return logger

def get_app_logger(name: str = 'app_main'):
    return LoggerSetup(name).create_logger()
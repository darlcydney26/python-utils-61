import logging
from logging.handlers import RotatingFileHandler
import os

class LoggerSetup:
    def __init__(self, name='app_logger', log_file='app.log', max_bytes=1048576, backups=3):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # prevent duplicate handlers on re-init
        if not self.logger.handlers:
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            
            handler = RotatingFileHandler(
                log_file, 
                maxBytes=max_bytes, 
                backupCount=backups
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            
            console = logging.StreamHandler()
            console.setFormatter(formatter)
            self.logger.addHandler(console)

    def get_logger(self):
        return self.logger

def get_instance(name='default'):
    return LoggerSetup(name=name).get_logger()

# Usage:
# log = get_instance('processor')
# log.info('System operational')
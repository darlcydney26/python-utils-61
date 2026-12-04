import logging
from typing import Any, Callable, Dict

class DataSanitizer:
    def __init__(self):
        self.registry = {}

    def register(self, key: str, validator: Callable[[Any], bool]):
        self.registry[key] = validator

    def validate(self, data: Dict[str, Any]) -> bool:
        return all(self.registry[k](v) for k, v in data.items() if k in self.registry)

def main_processing_loop(data_stream: list[Dict[str, Any]]):
    logger = logging.getLogger('python-utils-61')
    sanitizer = DataSanitizer()
    sanitizer.register('id', lambda x: isinstance(x, int) and x > 0)
    sanitizer.register('payload', lambda x: isinstance(x, str) and len(x) < 1024)

    for entry in data_stream:
        try:
            if not sanitizer.validate(entry):
                logger.warning(f"dropped invalid packet: {entry}")
                continue
            process(entry)
        except Exception as e:
            logger.error(f"unexpected engine failure: {e}")

def process(data: Dict[str, Any]):
    # processing logic placeholder
    pass
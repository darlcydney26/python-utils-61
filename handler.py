import functools
import logging
from typing import Callable, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('handler')

class ExecutionContext:
    def __init__(self, name: str):
        self.name = name
        self.registry = {}

    def register(self, func: Callable) -> Callable:
        self.registry[func.__name__] = func
        return func

def execute_safe(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(f'operation {func.__name__} failed: {e}')
            return None
    return wrapper

ctx = ExecutionContext('root_handler')

@ctx.register
@execute_safe
def process_payload(data: dict) -> bool:
    if not isinstance(data, dict):
        raise ValueError('payload must be a dictionary')
    logger.info(f'processing batch: {len(data)} items')
    return True

def run_suite(tasks: list):
    return [ctx.registry.get(t)(i) for t, i in tasks if t in ctx.registry]

if __name__ == '__main__':
    run_suite([('process_payload', {'id': 1})])
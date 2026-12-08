import functools
import logging
import time
from typing import Callable, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('python-utils-61')

class ExecutionContext:
    def __init__(self, retries: int = 3):
        self.retries = retries

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for attempt in range(self.retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logger.warning(f'attempt {attempt + 1} failed: {e}')
                    last_ex = e
                    time.sleep(0.1)
            raise last_ex
        return wrapper

def process_stream(data_source: Any, handler_func: Callable) -> list:
    results = []
    processor = ExecutionContext(retries=2)
    
    for item in data_source:
        try:
            decorated_op = processor(handler_func)
            results.append(decorated_op(item))
        except Exception as err:
            logger.error(f'critical failure on item {item}: {err}')
            continue
    return results

if __name__ == '__main__':
    data = [1, 2, 'err', 4]
    def my_op(x): return x * 2
    print(process_stream(data, my_op))
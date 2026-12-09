import functools
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

class EdgeCaseRegistry:
    def __init__(self):
        self.handlers = {}

    def register(self, exception_type: type):
        def decorator(func: Callable):
            self.handlers[exception_type] = func
            return func
        return decorator

    def execute(self, func: Callable, *args: Any, **kwargs: Any) -> Any:
        try:
            return func(*args, **kwargs)
        except Exception as e:
            handler = self.handlers.get(type(e))
            if handler:
                logger.warning(f"Intercepted edge case: {type(e).__name__}")
                return handler(e)
            raise

registry = EdgeCaseRegistry()

@registry.register(ValueError)
def handle_value_error(e):
    return None

@registry.register(ZeroDivisionError)
def handle_division(e):
    return float('inf')

def safe_process(func: Callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return registry.execute(func, *args, **kwargs)
    return wrapper

if __name__ == '__main__':
    @safe_process
    def compute_data(x, y):
        return x / y

    result = compute_data(10, 0)
    print(f"Computed result: {result}")
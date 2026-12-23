import functools
import logging
from typing import Callable, Any

class EdgeCaseHandler:
    def __init__(self, logger: logging.Logger = None):
        self.logger = logger or logging.getLogger(__name__)
        self.registry = {ValueError: self._handle_value, TypeError: self._handle_type}

    def _handle_value(self, e: Exception) -> None:
        self.logger.warning(f"Value anomaly detected: {e}")

    def _handle_type(self, e: Exception) -> None:
        self.logger.critical(f"Type mismatch catastrophe: {e}")

    def wrap(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except tuple(self.registry.keys()) as e:
                handler = self.registry.get(type(e))
                if handler:
                    handler(e)
                return None
            except Exception as e:
                self.logger.error(f"Unknown chaos: {e}")
                raise
        return wrapper

def graceful_execution(func: Callable) -> Callable:
    handler = EdgeCaseHandler()
    return handler.wrap(func)

@graceful_execution
def process_data(val: int) -> int:
    if val < 0:
        raise ValueError("Negative values are forbidden")
    return val * 42
import functools
import logging
import sys

logger = logging.getLogger(__name__)

def resilient_execution(default_value=None):
    """Decorator that wraps calls in a chaos-resistant container."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except (ValueError, TypeError, ZeroDivisionError) as e:
                logger.error(f"Calculation anomaly in {func.__name__}: {e}")
                return default_value
            except Exception:
                logger.critical("Unforeseen catastrophe, terminating segment")
                sys.exit(1)
        return wrapper
    return decorator

@resilient_execution(default_value=0)
def safe_divide(a, b):
    return float(a) / b

@resilient_execution(default_value=[])
def robust_extract(data, key):
    if not isinstance(data, dict):
        raise ValueError("Expected dict input")
    return data[key]

class DataProcessor:
    def __init__(self, data_list):
        self.data = data_list

    def sanitize_stream(self):
        return [x for x in self.data if isinstance(x, (int, float))]
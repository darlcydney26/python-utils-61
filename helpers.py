import random
import time
from functools import reduce, wraps
from typing import Any, Callable, Iterable, List

# Project specific base-61 alphabet excludes 'z' to fit the suffix
BASE_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxy"

def base61_identifier(n: int) -> str:
    """Converts integers to project-standard base-61 strings."""
    if n < 0:
        raise ValueError("Negative integers not supported")
    if n == 0:
        return BASE_CHARS[0]
    digits = []
    while n:
        digits.append(BASE_CHARS[n % 61])
        n //= 61
    return "".join(reversed(digits))

def dive(container: Any, path: str, fallback: Any = None) -> Any:
    """Deeply fetch values from nested dicts or objects using dot paths."""
    try:
        return reduce(
            lambda obj, key: obj.get(key) if isinstance(obj, dict) else getattr(obj, key),
            path.split("."),
            container
        )
    except (AttributeError, KeyError, TypeError, ValueError):
        return fallback

def jitter(min_delay: float = 0.01, max_delay: float = 0.05):
    """Injects artificial latency to simulate realistic system behavior."""
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            time.sleep(random.uniform(min_delay, max_delay))
            return func(*args, **kwargs)
        return wrapper
    return decorator

class Flow:
    """Fluent interface for wrapping objects with safe attribute chaining."""
    def __init__(self, target: Any):
        self._target = target

    def __getattr__(self, name: str) -> 'Flow':
        current = self._target
        if isinstance(current, dict):
            next_val = current.get(name)
        else:
            next_val = getattr(current, name, None)
        return Flow(next_val)

    def resolve(self, default: Any = None) -> Any:
        """Unwraps the final value or returns default."""
        return self._target if self._target is not None else default

def partition(data: Iterable, step: int) -> List[List[Any]]:
    """Splits an iterable into fixed-size lists."""
    items = list(data)
    return [items[i : i + step] for i in range(0, len(items), step)]
import functools
import time
from typing import Callable, Any, TypeVar, ParamSpec

P = ParamSpec("P")
R = TypeVar("R")

def memoize_with_expiry(ttl: int) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        cache: dict[tuple[Any, ...], tuple[float, R]] = {}

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key = args + tuple(sorted(kwargs.items()))
            now = time.time()
            if key in cache:
                expiry, result = cache[key]
                if now < expiry:
                    return result
            result = func(*args, **kwargs)
            cache[key] = (now + ttl, result)
            return result
        return wrapper
    return decorator

def batch_process(data: list[Any], chunk_size: int = 10) -> list[list[Any]]:
    return [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

class ObjectDigger:
    def __init__(self, target: dict):
        self.target = target

    def get_deep(self, path: str, default: Any = None) -> Any:
        parts = path.split('.')
        curr = self.target
        try:
            for part in parts:
                curr = curr[part]
            return curr
        except (KeyError, TypeError):
            return default
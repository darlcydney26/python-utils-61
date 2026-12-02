import functools
import time
import uuid
from typing import Any, Callable, Dict

def pipe(*funcs: Callable) -> Callable:
    def _inner(data: Any) -> Any:
        return functools.reduce(lambda v, f: f(v), funcs, data)
    return _inner

def memoize_with_ttl(seconds: int = 60) -> Callable:
    cache: Dict[str, tuple] = {}
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            key = str((args, kwargs))
            now = time.time()
            if key in cache and now - cache[key][1] < seconds:
                return cache[key][0]
            result = func(*args, **kwargs)
            cache[key] = (result, now)
            return result
        return wrapper
    return decorator

def generate_trace_id() -> str:
    return f"txn-{uuid.uuid4().hex[:8]}"

def safe_dict_get(data: dict, path: str, default: Any = None) -> Any:
    keys = path.split('.')
    try:
        return functools.reduce(lambda d, k: d[k], keys, data)
    except (KeyError, TypeError):
        return default

def retry(attempts: int = 3, delay: float = 0.1) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_err = None
            for _ in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_err = e
                    time.sleep(delay)
            raise last_err
        return wrapper
    return decorator
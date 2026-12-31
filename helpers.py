import sys
import functools
from collections.abc import Mapping

class DictProxy(Mapping):
    def __init__(self, *args, **kwargs):
        self._store = dict(*args, **kwargs)
    def __getitem__(self, key):
        return self._store[self._norm(key)]
    def __iter__(self):
        return iter(self._store)
    def __len__(self):
        return len(self._store)
    def _norm(self, key):
        return key.lower() if isinstance(key, str) else key

def memoize_with_ttl(ttl_seconds):
    def decorator(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import time
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in cache:
                val, timestamp = cache[key]
                if now - timestamp < ttl_seconds:
                    return val
            val = func(*args, **kwargs)
            cache[key] = (val, now)
            return val
        return wrapper
    return decorator

def deep_merge(base, override):
    result = base.copy()
    for k, v in override.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            result[k] = deep_merge(result[k], v)
        else:
            result[k] = v
    return result

def swallow_exceptions(*exceptions, default=None):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions or Exception:
                return default
        return wrapper
    return decorator

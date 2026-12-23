import collections.abc
import functools
from typing import Any, Callable, TypeVar, Iterable

T = TypeVar('T')

def deep_flatten(items: Iterable[Any]) -> Iterable[Any]:
    for item in items:
        if isinstance(item, (list, tuple, set)) and not isinstance(item, (str, bytes)):
            yield from deep_flatten(item)
        else:
            yield item

def compose(*functions: Callable[[Any], Any]) -> Callable[[Any], Any]:
    def _compose(f: Callable, g: Callable) -> Callable:
        return lambda x: f(g(x))
    return functools.reduce(_compose, functions, lambda x: x)

def memoize_with_expiry(ttl: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        cache = {}
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            import time
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in cache and (now - cache[key]['time'] < ttl):
                return cache[key]['value']
            result = func(*args, **kwargs)
            cache[key] = {'value': result, 'time': now}
            return result
        return wrapper
    return decorator

def pluck(data: list[dict], key: str) -> list[Any]:
    return [d.get(key) for d in data if isinstance(d, dict) and key in d]
import functools
import time
import itertools
from typing import Callable, Any, Iterable, List

def pipe(data: Any, *funcs: Callable) -> Any:
    return functools.reduce(lambda acc, f: f(acc), funcs, data)

def chunk(iterable: Iterable, size: int) -> Iterable:
    it = iter(iterable)
    return iter(lambda: tuple(itertools.islice(it, size)), ())

def throttle(seconds: float):
    def decorator(func: Callable):
        last_called = [0.0]
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            if elapsed < seconds:
                time.sleep(seconds - elapsed)
            result = func(*args, **kwargs)
            last_called[0] = time.time()
            return result
        return wrapper
    return decorator

def flatten(nested: Iterable) -> List[Any]:
    result = []
    for item in nested:
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def compose(*funcs: Callable) -> Callable:
    return lambda x: functools.reduce(lambda v, f: f(v), reversed(funcs), x)

def memoize_once(func: Callable) -> Callable:
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper
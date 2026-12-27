import collections
import functools
import itertools

def deep_flatten(items):
    """Flattens nested iterables using recursive generator magic."""
    for x in items:
        if isinstance(x, (list, tuple, set)):
            yield from deep_flatten(x)
        else:
            yield x

def batch_process(iterable, size):
    """Chunking strategy for memory-efficient iteration."""
    it = iter(iterable)
    return iter(lambda: list(itertools.islice(it, size)), [])

def memoize_with_expiry(ttl):
    """Decorator for cache expiration using function attributes."""
    def decorator(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            import time
            now = time.time()
            if args in cache:
                val, ts = cache[args]
                if now - ts < ttl:
                    return val
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator

def pipe(data, *funcs):
    """Functional composition pipeline for data transformation."""
    return functools.reduce(lambda v, f: f(v), funcs, data)

def pluck(data, key, default=None):
    """Safe extraction of dictionary keys via dot notation."""
    return functools.reduce(lambda d, k: d.get(k, {}) if isinstance(d, dict) else default, key.split('.'), data) or default
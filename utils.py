from functools import reduce
import operator

def deep_get(dct, keys, default=None):
    return reduce(lambda d, k: d.get(k, default) if isinstance(d, dict) else default, keys.split('.'), dct)

def chunk_iterable(iterable, size):
    iterator = iter(iterable)
    while True:
        chunk = [item for _, item in zip(range(size), iterator)]
        if not chunk:
            break
        yield chunk

def flatten_list(nested):
    return reduce(lambda a, b: a + (flatten_list(b) if isinstance(b, list) else [b]), nested, [])

def memoize_with_expiry(duration):
    def decorator(func):
        cache = {}
        import time
        def wrapper(*args, **kwargs):
            key = (args, tuple(kwargs.items()))
            now = time.time()
            if key in cache:
                result, timestamp = cache[key]
                if now - timestamp < duration:
                    return result
            result = func(*args, **kwargs)
            cache[key] = (result, now)
            return result
        return wrapper
    return decorator

def pluck(iterable, key):
    return [deep_get(item, key) for item in iterable]
import sys
from functools import reduce

def deep_get(mapping, keys, default=None):
    return reduce(lambda d, k: d.get(k, default) if isinstance(d, dict) else default, keys, mapping)

def memoize_with_expiry(expiration):
    def decorator(func):
        cache = {}
        def wrapper(*args):
            now = __import__('time').time()
            if args in cache:
                result, timestamp = cache[args]
                if now - timestamp < expiration:
                    return result
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator

class AttributeDict(dict):
    def __getattr__(self, key):
        try:
            return self[key]
        except KeyError as e:
            raise AttributeError(e)
    def __setattr__(self, key, value):
        self[key] = value

def chunk_iterable(iterable, size):
    iterator = iter(iterable)
    while chunk := tuple(__import__('itertools').islice(iterator, size)):
        yield chunk

def flatten_list(nested):
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten_list(item)
        else:
            yield item

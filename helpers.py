import functools
import time

class memoized_with_ttl:
    def __init__(self, ttl=300):
        self.ttl = ttl
        self.cache = {}
        self.timestamps = {}

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in self.cache:
                if now - self.timestamps[key] < self.ttl:
                    return self.cache[key]
            value = func(*args, **kwargs)
            self.cache[key] = value
            self.timestamps[key] = now
            return value
        return wrapper

def fast_flatten(nested_iterable):
    def _flatten(items):
        for x in items:
            if isinstance(x, (list, tuple, set)):
                yield from _flatten(x)
            else:
                yield x
    return list(_flatten(nested_iterable))

def batch_generator(iterable, size=100):
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) >= size:
            yield batch
            batch = []
    if batch:
        yield batch

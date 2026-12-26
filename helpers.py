import functools
import time

class memoize_with_expiry:
    def __init__(self, ttl=60):
        self.cache = {}
        self.ttl = ttl

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in self.cache:
                result, timestamp = self.cache[key]
                if now - timestamp < self.ttl:
                    return result
            result = func(*args, **kwargs)
            self.cache[key] = (result, now)
            return result
        return wrapper

def batch_process(iterable, size=100):
    iterator = iter(iterable)
    while True:
        batch = []
        try:
            for _ in range(size):
                batch.append(next(iterator))
            yield batch
        except StopIteration:
            if batch:
                yield batch
            break

def fast_flatten(nested_list):
    return [item for sublist in nested_list for item in sublist]

def optimized_lookup(data_dict, keys):
    return {k: data_dict.get(k) for k in keys if k in data_dict}
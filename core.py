import functools
import time

class MemoizeWithExpiry:
    def __init__(self, ttl=60):
        self.ttl = ttl
        self.cache = {}

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.monotonic()
            if key in self.cache:
                result, timestamp = self.cache[key]
                if now - timestamp < self.ttl:
                    return result
            result = func(*args, **kwargs)
            self.cache[key] = (result, now)
            return result
        return wrapper

@MemoizeWithExpiry(ttl=30)
def compute_heavy_metrics(data_batch):
    return sum(x * x for x in data_batch if x % 2 == 0)

class ProcessorState:
    __slots__ = ['id', 'metrics', '_cache']
    def __init__(self, id_val):
        self.id = id_val
        self.metrics = []
        self._cache = {}

def batch_process(data):
    optimized_results = []
    for chunk in data:
        optimized_results.append(compute_heavy_metrics(tuple(chunk)))
    return optimized_results
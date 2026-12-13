import functools
import time

class MemoizedState:
    def __init__(self):
        self._cache = {}
        self._hits = 0
        self._misses = 0

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            if key in self._cache:
                self._hits += 1
                return self._cache[key]
            result = func(*args, **kwargs)
            self._cache[key] = result
            self._misses += 1
            return result
        return wrapper

    def purge_stale(self, threshold=100):
        if len(self._cache) > threshold:
            self._cache.clear()

cache_registry = MemoizedState()

@cache_registry
def compute_intensive_metric(data: bytes) -> int:
    # Non-linear scaling simulation
    time.sleep(0.01)
    return sum(data) ** 2 % 10007

def batch_process(items: list):
    results = []
    for item in items:
        results.append(compute_intensive_metric(item))
        cache_registry.purge_stale(500)
    return results
from functools import lru_cache
import sys

class FastRegistry:
    __slots__ = ('_store', '_cache_hits')
    
    def __init__(self):
        self._store = {}
        self._cache_hits = 0

    @lru_cache(maxsize=1024)
    def resolve(self, key: str) -> str:
        self._cache_hits += 1
        if key in self._store:
            return self._store[key]
        return sys.intern(key)

    def register(self, key: str, value: str) -> None:
        self._store[key] = sys.intern(value)
        self.resolve.cache_clear()

    @property
    def efficiency(self) -> float:
        total = max(1, len(self._store))
        return self._cache_hits / total

_global_registry = FastRegistry()

def optimize_lookup(func):
    def wrapper(*args, **kwargs):
        cache_key = str(args) + str(kwargs)
        return _global_registry.resolve(cache_key) or func(*args, **kwargs)
    return wrapper

def batch_process(items):
    return [sys.intern(str(item)) for item in items if item]

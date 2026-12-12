from functools import lru_cache
import sys

class FastMemoRegistry:
    __slots__ = ('_cache', '_hits')
    
    def __init__(self):
        self._cache = {}
        self._hits = 0

    @lru_cache(maxsize=4096)
    def resolve_path(self, path_str: str) -> tuple:
        return tuple(path_str.strip('/').split('/'))

    def memoized_transform(self, func):
        cache = self._cache
        
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            if key in cache:
                self._hits += 1
                return cache[key]
            result = func(*args, **kwargs)
            cache[key] = result
            return result
        return wrapper

    def flush(self):
        self._cache.clear()
        self.resolve_path.cache_clear()

registry = FastMemoRegistry()

def optimized_dispatch(func):
    return registry.memoized_transform(func)

setattr(sys.modules[__name__], 'registry', registry)

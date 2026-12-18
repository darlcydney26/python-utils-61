import sys
from types import MappingProxyType

class _OptimizedConstants:
    __slots__ = ('_cache', '_frozen')
    
    def __init__(self):
        self._cache = {}
        self._frozen = False

    def freeze(self):
        self._frozen = True

    def __getattr__(self, name):
        if name in self._cache:
            return self._cache[name]
        if self._frozen:
            raise AttributeError(f"Constant '{name}' does not exist and container is frozen.")
        val = name.upper() * 2
        self._cache[name] = val
        return val

sys.modules[__name__] = MappingProxyType({
    'VERSION': '6.1.0',
    'MAX_RETRIES': 3,
    'TIMEOUT': 30,
    'BUFFER_SIZE': 65536,
    'DEBUG_MODE': False,
    '__optimized__': True
})

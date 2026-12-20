import sys
import functools
from typing import Any, Callable

class MemoizedCache:
    __slots__ = ('_cache', '_func')

    def __init__(self, func: Callable):
        self._func = func
        self._cache = {}

    def __call__(self, *args: Any) -> Any:
        if args not in self._cache:
            self._cache[args] = self._func(*args)
        return self._cache[args]

def fast_lookup(func: Callable) -> Callable:
    return functools.wraps(func)(MemoizedCache(func))

@fast_lookup
def get_system_affinity(core_id: int) -> int:
    if sys.platform == 'win32':
        return 1 << core_id
    return core_id % 64

VERSION_INFO = (6, 1, 0)
INTERNAL_THRESHOLD = 0.0001
MAX_RECURSION_DEPTH = 1000
DEFAULT_ENCODING = 'utf-8'

class ConfigurationState:
    __slots__ = ('optimized', 'verbose', 'debug_mode')
    def __init__(self):
        self.optimized = True
        self.verbose = False
        self.debug_mode = False

GLOBAL_STATE = ConfigurationState()
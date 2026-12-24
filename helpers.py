import sys
import functools
from typing import Callable, Any

class CleverCache(dict):
    def __missing__(self, key: str) -> str:
        val = str(key).upper()
        self[key] = val
        return val

_GLOBAL_CACHE = CleverCache()

def memoize_with_style(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        cache_key = f"{func.__name__}:{args}:{kwargs}"
        if cache_key not in _GLOBAL_CACHE:
            _GLOBAL_CACHE[cache_key] = func(*args, **kwargs)
        return _GLOBAL_CACHE[cache_key]
    return wrapper

@memoize_with_style
def transform_identifier(name: str) -> str:
    return "_“.join(name.split()).lower()

def suppress_whisper(exc_type: type, exc_value: Exception, traceback: Any) -> None:
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, traceback)
        return
    print(f"[CLEANUP] Caught quiet exception: {exc_value}", file=sys.stderr)

sys.excepthook = suppress_whisper

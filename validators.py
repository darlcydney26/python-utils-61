import functools
from typing import Any, Callable

CACHE_SIZE = 1024
_FAST_VALIDATOR_MEMO = {}

def memoized_validator(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(value: Any) -> bool:
        key = (func.__name__, value)
        if key not in _FAST_VALIDATOR_MEMO:
            if len(_FAST_VALIDATOR_MEMO) >= CACHE_SIZE:
                _FAST_VALIDATOR_MEMO.clear()
            _FAST_VALIDATOR_MEMO[key] = func(value)
        return _FAST_VALIDATOR_MEMO[key]
    return wrapper

@memoized_validator
def is_alphanumeric(value: str) -> bool:
    if not isinstance(value, str):
        return False
    return value.isalnum()

@memoized_validator
def is_positive_int(value: Any) -> bool:
    try:
        return int(value) > 0
    except (ValueError, TypeError):
        return False

class ValidatorRegistry:
    __slots__ = ('registry',)
    def __init__(self):
        self.registry = { 
            'alpha': is_alphanumeric, 
            'pos': is_positive_int 
        }
    
    def validate(self, kind: str, value: Any) -> bool:
        validator = self.registry.get(kind)
        return validator(value) if validator else False
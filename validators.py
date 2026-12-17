import re
from typing import Any, Callable

def validate_shape(data: Any, schema: dict[str, type]) -> bool:
    return all(isinstance(data.get(k), t) for k, t in schema.items())

def guard(predicate: Callable[..., bool], error_msg: str = "") -> Callable:
    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            if not predicate(*args, **kwargs):
                raise ValueError(error_msg or f"Guard failed for {func.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@guard(lambda x: isinstance(x, str) and len(x) > 0, "Must be non-empty string")
def sanitize_string(val: str) -> str:
    return re.sub(r'[^a-zA-Z0-9_\s]', '', val).strip()

def chain_validators(*validators: Callable[[Any], bool]) -> Callable[[Any], bool]:
    return lambda val: all(v(val) for v in validators)

email_check = chain_validators(
    lambda x: isinstance(x, str),
    lambda x: '@' in x,
    lambda x: len(x.split('@')[1]) > 3
)

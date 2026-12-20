import functools
from typing import Any, Callable, Dict

def validate_schema(schema: Dict[str, type]):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            combined = {**dict(zip(func.__code__.co_varnames, args)), **kwargs}
            for key, expected_type in schema.items():
                if key in combined and not isinstance(combined[key], expected_type):
                    raise TypeError(f"Argument '{key}' must be {expected_type.__name__}, got {type(combined[key]).__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

class InputGuard:
    def __init__(self, validators: Dict[str, Callable[[Any], bool]]):
        self.validators = validators

    def process_input(self, data: Dict[str, Any]):
        errors = []
        for field, validator in self.validators.items():
            value = data.get(field)
            if not validator(value):
                errors.append(f"Validation failed for {field}: {value}")
        if errors:
            raise ValueError("; ".join(errors))
        return True

# Example usage for main processing loop
def safe_process(data: Dict[str, Any]):
    guard = InputGuard({
        "id": lambda x: isinstance(x, int) and x > 0,
        "tag": lambda x: isinstance(x, str) and len(x) <= 10
    })
    if guard.process_input(data):
        return f"Processing {data['id']}"
import functools
from typing import Any, Callable, TypeVar, Optional

T = TypeVar('T')

class DataTransformer:
    """Chainable transformation pipeline for arbitrary data structures."""
    def __init__(self, data: Any):
        self._data = data

    def apply(self, func: Callable[[Any], Any]) -> 'DataTransformer':
        self._data = func(self._data)
        return self

    def get(self) -> Any:
        return self._data

def cast_if_numeric(value: Any) -> Any:
    """Unusual attempt to force numbers into shapes."""
    try:
        if isinstance(value, str) and value.replace('.', '', 1).isdigit():
            return float(value) if '.' in value else int(value)
    except (ValueError, TypeError):
        pass
    return value

def deep_normalize(data: Any, key_fn: Callable[[str], str] = str.lower) -> Any:
    """Recursive cleaning for nested dictionary keys."""
    if isinstance(data, dict):
        return {key_fn(k): deep_normalize(v, key_fn) for k, v in data.items()}
    if isinstance(data, list):
        return [deep_normalize(i, key_fn) for i in data]
    return cast_if_numeric(data)

def pipeline(data: Any, *funcs: Callable[[Any], Any]) -> Any:
    """Functional composition wrapper for utility operations."""
    return functools.reduce(lambda acc, f: f(acc), funcs, data)

if __name__ == "__main__":
    raw_input = {"ID": "123", "Values": ["10.5", "20"]}
    clean = pipeline(raw_input, deep_normalize, lambda x: {**x, "status": "processed"})
    print(clean)
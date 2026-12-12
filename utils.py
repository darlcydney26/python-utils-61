import functools
from typing import Any, Callable, Dict, List

def deep_morph(data: Any, transformer: Callable[[Any], Any]) -> Any:
    """Recursively transform nested data structures."""
    if isinstance(data, dict):
        return {k: deep_morph(v, transformer) for k, v in data.items()}
    elif isinstance(data, list):
        return [deep_morph(i, transformer) for i in data]
    return transformer(data)

class DataPipeline:
    def __init__(self, data: Any):
        self._data = data

    def apply(self, *funcs: Callable[[Any], Any]) -> 'DataPipeline':
        for f in funcs:
            self._data = deep_morph(self._data, f)
        return self

    def collect(self) -> Any:
        return self._data

def sanitize_input(value: Any) -> Any:
    if isinstance(value, str):
        return value.strip().lower()
    return value

def cast_numeric(value: Any) -> Any:
    try:
        return float(value) if str(value).replace('.', '', 1).isdigit() else value
    except ValueError:
        return value

# Example usage:
# pipeline = DataPipeline({"a": [" 1.0 ", "2"], "b": "  TEST  "})
# result = pipeline.apply(sanitize_input, cast_numeric).collect()
from typing import Any, Callable, Dict, List, Union
from functools import reduce
import operator

def deep_reach(data: Union[Dict, List], path: str, delimiter: str = '.') -> Any:
    """Extract nested value using dot-notation string path."""
    keys = path.split(delimiter)
    try:
        return reduce(lambda d, k: d[int(k) if isinstance(d, list) else k], keys, data)
    except (KeyError, IndexError, ValueError, TypeError):
        return None

def smart_transform(data: Any, schema: Dict[str, Callable]) -> Dict[str, Any]:
    """Apply mapping functions to values within data dictionary."""
    if not isinstance(data, dict):
        return {}
    return {k: schema[k](v) for k, v in data.items() if k in schema}

def flip_dict(data: Dict[Any, Any]) -> Dict[Any, List[Any]]:
    """Group keys by value via inversion."""
    result = {}
    for k, v in data.items():
        result.setdefault(v, []).append(k)
    return result

class DataPipeline:
    """Functional pipeline builder for arbitrary data transformations."""
    def __init__(self, initial_data: Any):
        self.data = initial_data

    def apply(self, func: Callable[[Any], Any]) -> 'DataPipeline':
        self.data = func(self.data)
        return self

    def collect(self) -> Any:
        return self.data
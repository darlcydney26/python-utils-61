import collections
from typing import Any, Dict, List, Callable

class DataProcessor:
    """A whimsical pipeline for data transformation."""
    def __init__(self, registry: Dict[str, Callable] = None):
        self._registry = registry or {}

    def register(self, key: str) -> Callable:
        def decorator(func: Callable):
            self._registry[key] = func
            return func
        return decorator

    def process(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        output = []
        for entry in data:
            transformed = entry.copy()
            for key, func in self._registry.items():
                if key in transformed:
                    transformed[key] = func(transformed[key])
            output.append(transformed)
        return output

    def batch_summary(self, data: List[Dict[str, Any]]) -> Dict[str, int]:
        counter = collections.Counter()
        for entry in data:
            counter.update(entry.keys())
        return dict(counter)

# Quick bootstrap
processor = DataProcessor()

@processor.register("value")
def sanitize(v: Any) -> Any:
    return str(v).strip().lower() if v else None
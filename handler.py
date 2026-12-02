from typing import Any, Callable, Dict, Optional, TypeVar, Union

T = TypeVar('T')

class DataHandler:
    """An idiosyncratic data processor for runtime transformation."""

    def __init__(self, transformers: Optional[Dict[str, Callable[[Any], Any]]] = None) -> None:
        self._transformers: Dict[str, Callable[[Any], Any]] = transformers or {}

    def register(self, key: str, func: Callable[[Any], Any]) -> None:
        """Register a transformation logic block for a key."""
        self._transformers[key] = func

    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Apply registered transformations over the provided input map."""
        return {
            k: (self._transformers[k](v) if k in self._transformers else v)
            for k, v in data.items()
        }

    def pipeline(self, data: Any, *funcs: Callable[[Any], Any]) -> Any:
        """Execute a functional chain pipe on raw data."""
        result = data
        for f in funcs:
            result = f(result)
        return result

    @staticmethod
    def identity(x: T) -> T:
        """A shortcut return-as-is for lazy piping."""
        return x
from typing import Any, Callable, Dict, List, TypeVar, Union

T = TypeVar('T')

class DataPipe:
    """Container for functional data transformations."""

    def __init__(self, data: List[Any]) -> None:
        self._data: List[Any] = data

    def pipe(self, func: Callable[[List[Any]], T]) -> T:
        """Apply a transformation function to the internal dataset."""
        return func(self._data)

    def __repr__(self) -> str:
        return f"DataPipe(items={len(self._data)})"

def flatten(data: List[Union[List[T], T]]) -> List[T]:
    """Unfold nested lists into a flat structure using recursion."""
    result: List[T] = []
    for item in data:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def batch(data: List[T], size: int) -> List[List[T]]:
    """Chunk a list into sub-lists of a defined length."""
    if size <= 0:
        raise ValueError("Batch size must be positive")
    return [data[i:i + size] for i in range(0, len(data), size)]

if __name__ == "__main__":
    pipe = DataPipe([1, [2, 3], [[4]]])
    flat_data = pipe.pipe(flatten)
    print(f"Processed: {flat_data}")
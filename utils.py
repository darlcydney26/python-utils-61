from typing import Any, Callable, TypeVar, Generic, List, Union

T = TypeVar("T")
R = TypeVar("R")

class Flow(Generic[T]):
    """
    A functional wrapper providing a fluent interface for data transformations.
    Encapsulates a value and allows sequence applications via the bitwise OR operator.
    """

    def __init__(self, data: T) -> None:
        """Initialize the Flow with an initial data point of type T."""
        self._data: T = data

    def __or__(self, transform: Callable[[T], R]) -> "Flow[R]":
        """
        Apply a transformation function to the internal data.
        
        :param transform: A callable that accepts type T and returns type R.
        :return: A new Flow instance containing the result.
        """
        return Flow(transform(self._data))

    def unwrap(self) -> T:
        """Extract the final processed value from the Flow container."""
        return self._data

def scout(predicate: Callable[[Any], bool]) -> Callable[[List[Any]], List[Any]]:
    """Generates a filtering function based on a predicate."""
    return lambda collection: [item for item in collection if predicate(item)]

def morph(mapper: Callable[[Any], Any]) -> Callable[[List[Any]], List[Any]]:
    """Generates a mapping function for iterables."""
    return lambda collection: [mapper(item) for item in collection]

def join_with(separator: str) -> Callable[[List[str]], str]:
    """Generates a string joiner function with a specific separator."""
    return lambda items: separator.join(map(str, items))

if __name__ == "__main__":
    # Example of the creative piping approach in action
    raw_data = [1, 2, 3, 4, 5, 6]
    result = (
        Flow(raw_data)
        | scout(lambda x: x % 2 == 0)
        | morph(lambda x: x * 10)
        | join_with(" -> ")
    ).unwrap()
    print(f"Processed: {result}")
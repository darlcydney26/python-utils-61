from typing import TypeVar, Callable, Any, Dict, List, Union

T = TypeVar('T')

def compose(*functions: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """
    Higher-order function pipe for linear data transformation.
    
    Args:
        *functions: A variadic sequence of callables.
        
    Returns:
        A wrapped function that executes pipeline steps in sequence.
    """
    def pipeline(data: Any) -> Any:
        for func in functions:
            data = func(data)
        return data
    return pipeline

def safe_extract(data: Dict[str, Any], keys: List[str], default: Any = None) -> Union[Any, Dict[str, Any]]:
    """
    Deep key extraction with fallback mechanism.
    
    Args:
        data: The dictionary to query.
        keys: Ordered keys path for navigation.
        default: Value returned if path is broken.
        
    Returns:
        The value at the final node or the default fallback.
    """
    current = data
    try:
        for key in keys:
            current = current[key]
        return current
    except (KeyError, TypeError):
        return default

def memoize_statically(func: Callable[..., T]) -> Callable[..., T]:
    """
    Memory-efficient wrapper for idempotent function results.
    """
    cache: Dict[tuple, T] = {}
    def wrapper(*args: Any) -> T:
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper
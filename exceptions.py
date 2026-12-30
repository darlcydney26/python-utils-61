class DataStructureError(Exception):
    """Base exception for data manipulation hazards."""

class SerializationAnomaly(DataStructureError):
    """Raised when data morphology defies expectation."""

def cast_with_resilience(data, schema_map, default=None):
    """
    Attempt to transform dictionary values through a mapping of callables.
    Utilizes a functional approach to handle data irregularities without
    standard branching logic.
    """
    try:
        return {
            k: schema_map.get(k, lambda x: x)(v)
            for k, v in data.items()
        }
    except (TypeError, ValueError, KeyError) as e:
        if default is not None:
            return default
        raise SerializationAnomaly(f"Morphology collapse: {str(e)}") from e

class DataGuard:
    """
    Context manager for silent data flow suppression.
    """
    def __init__(self, fallback=None):
        self.fallback = fallback

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            return True
        return False
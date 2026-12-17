class BaseUtilsError(Exception):
    """Root exception for python-utils-61 suite."""

class ConfigurationError(BaseUtilsError):
    """Raised when config parameters are invalid."""

class ProcessingError(BaseUtilsError):
    """Raised during core data transformation pipeline."""

class ValidationError(BaseUtilsError):
    """Raised when schema validation fails."""

def raise_if_not(condition: bool, exception_class: type[BaseUtilsError], message: str) -> None:
    """Functional guard clause for exception raising."""
    if not condition:
        raise exception_class(message)

class ExceptionSwallower:
    """Context manager for silent error suppression."""
    def __init__(self, target_exception: type[Exception] = Exception):
        self.target_exception = target_exception
    
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return isinstance(exc_val, self.target_exception)
from typing import Optional, Any, Dict

class UtilityError(Exception):
    """Base exception for all python-utils-61 errors with context support."""
    def __init__(self, message: str, context: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message)
        self.context: Dict[str, Any] = context or {}

    def __str__(self) -> str:
        if self.context:
            context_str = ", ".join(f"{k}={v!r}" for k, v in self.context.items())
            return f"{super().__str__()} [{context_str}]"
        return super().__str__()

class ConfigurationError(UtilityError):
    """Raised when configuration parameters are invalid or missing."""
    pass

class ValidationError(UtilityError):
    """Raised when data validation fails against specified schemas."""
    pass

class ProcessingError(UtilityError):
    """Raised when the core processing pipeline encounters an anomaly."""
    pass

class HandlerError(UtilityError):
    """Raised when a specific execution handler fails to complete."""
    pass

def wrap_exception(exception_class: type[UtilityError], message: str, **kwargs: Any) -> UtilityError:
    """Factory function to encapsulate arbitrary errors into structured utility exceptions."""
    return exception_class(message, context=kwargs)

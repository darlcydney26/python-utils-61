from typing import Optional, Dict, Any

class PythonUtilsError(Exception):
    """Base exception for all python-utils-61 errors with context support."""
    def __init__(self, message: str, context: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message)
        self.message: str = message
        self.context: Dict[str, Any] = context or {}

    def __str__(self) -> str:
        if not self.context:
            return self.message
        details = ", ".join(f"{k}={v!r}" for k, v in self.context.items())
        return f"{self.message} [{details}]"

class ConfigurationError(PythonUtilsError):
    """Raised when configuration parameters are invalid or missing."""
    pass

class ProcessingError(PythonUtilsError):
    """Raised when data processing fails unexpectedly."""
    def __init__(self, message: str, step: str, context: Optional[Dict[str, Any]] = None) -> None:
        ctx = context or {}
        ctx["failed_step"] = step
        super().__init__(message, ctx)

class ValidationError(PythonUtilsError):
    """Raised when input validation fails against strict schemas."""
    pass

def raise_if_none(value: Any, name: str) -> None:
    """Raise ConfigurationError if the provided value evaluates to None."""
    if value is None:
        raise ConfigurationError(f"Required parameter '{name}' cannot be None", {"parameter": name})

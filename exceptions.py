from typing import Type, Any, Optional

class BaseAppException(Exception):
    """Base exception for the 61-utils package."""
    def __init__(self, message: str, context: Optional[dict] = None):
        super().__init__(message)
        self.context = context or {}

class ConfigurationError(BaseAppException):
    """Raised when config parameters are invalid."""

class ProcessingError(BaseAppException):
    """Raised during data transformation failures."""

class Registry:
    """Metaclass-like registry for dynamic exception mapping."""
    _map = {}

    @classmethod
    def register(cls, error_code: str):
        def decorator(exc_cls: Type[BaseAppException]):
            cls._map[error_code] = exc_cls
            return exc_cls
        return decorator

    @classmethod
    def create(cls, code: str, msg: str, ctx: Any = None) -> BaseAppException:
        exc_type = cls._map.get(code, BaseAppException)
        return exc_type(msg, ctx)

@Registry.register('VAL_001')
class ValidationError(BaseAppException):
    pass

@Registry.register('IO_001')
class FileAccessError(BaseAppException):
    pass
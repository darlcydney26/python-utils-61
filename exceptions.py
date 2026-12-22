class UtilError(Exception):
    pass

class ConfigurationError(UtilError):
    pass

class ValidationError(UtilError):
    def __init__(self, message, field=None):
        super().__init__(message)
        self.field = field

class ProcessingError(UtilError):
    def __init__(self, message, original_exception=None):
        super().__init__(message)
        self.__cause__ = original_exception

def guard(condition, exception_cls=UtilError, message="Guard condition failed"):
    if not condition:
        raise exception_cls(message)
    return True

def suppress_errors(*exceptions):
    from functools import wraps
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions:
                return None
        return wrapper
    return decorator

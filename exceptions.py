class UtilityError(Exception):
    def __init__(self, message, error_code=None):
        self.message = message
        self.error_code = error_code or 61
        super().__init__(f"[Code {self.error_code}] {self.message}")

class ConfigurationError(UtilityError):
    def __init__(self, key):
        super().__init__(f"Missing or invalid configuration for key: {key}", 62)

class ProcessingError(UtilityError):
    def __init__(self, operation, reason):
        super().__init__(f"Failed during '{operation}': {reason}", 63)

def guard_execution(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except UtilityError as ue:
            raise
        except Exception as e:
            raise ProcessingError(func.__name__, str(e)) from e
    return wrapper

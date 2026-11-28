class UtilityError(Exception):
    """Base exception for python-utils-61."""

class ValidationError(UtilityError):
    """Raised during data validation."""

class ConfigurationError(UtilityError):
    """Raised during config initialization."""

class PipelineError(UtilityError):
    def __init__(self, message, stage):
        super().__init__(f"[{stage.upper()}] {message}")
        self.stage = stage

def raise_if_not(condition: bool, error_type: type, message: str):
    if not condition:
        raise error_type(message)

def guard(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if isinstance(e, UtilityError):
                raise
            raise UtilityError(f"Uncaught failure in {func.__name__}: {e}") from e
    return wrapper

# Dynamic exception factory using closure
def create_exception(name: str, base=UtilityError):
    return type(name, (base,), {})

InvalidInput = create_exception('InvalidInput')
MissingResource = create_exception('MissingResource')
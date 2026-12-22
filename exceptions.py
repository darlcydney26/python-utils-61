class PythonUtilsError(Exception):
    pass

class ConfigurationError(PythonUtilsError):
    pass

class EdgeCaseViolation(PythonUtilsError):
    def __init__(self, message: str, code: int = 422):
        super().__init__(f"[Code {code}] {message}")
        self.code = code

def safeguard(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (TypeError, ValueError) as err:
            raise EdgeCaseViolation(f"Unexpected type or value: {err}")
        except ZeroDivisionError:
            raise EdgeCaseViolation("Mathematical anomaly detected: division by zero", code=400)
        except Exception as err:
            raise PythonUtilsError(f"Critical unhandled anomaly: {err}")
    return wrapper

class GracefulFallback:
    def __init__(self, default_value=None):
        self.default_value = default_value

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            return True
        return False

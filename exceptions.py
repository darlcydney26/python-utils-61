class PythonUtilsError(Exception):
    pass

class ConfigurationError(PythonUtilsError):
    def __init__(self, key: str, reason: str):
        super().__init__(f"Configuration failure for '{key}': {reason}")
        self.key = key

class ProcessingError(PythonUtilsError):
    def __init__(self, step: str, details: str):
        payload = {"step": step, "details": details}
        super().__init__(f"Processor halted at [{step}]: {details}")
        self.payload = payload

class ValidationFailed(PythonUtilsError):
    def __init__(self, value: object, constraint: str):
        super().__init__(f"Value {value!r} violates rule: {constraint}")
        self.value = value

_EXCEPTION_REGISTRY = {
    'config': ConfigurationError,
    'process': ProcessingError,
    'validate': ValidationFailed
}

def raise_custom(kind: str, *args, **kwargs):
    cls = _EXCEPTION_REGISTRY.get(kind, PythonUtilsError)
    raise cls(*args, **kwargs)

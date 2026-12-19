import re

class DataValidator:
    __slots__ = ('_rules',)

    def __init__(self, rules: dict):
        self._rules = rules

    def __call__(self, data: dict) -> bool:
        for field, pattern in self._rules.items():
            value = data.get(field)
            if not isinstance(value, str) or not re.match(pattern, value):
                return False
        return True

    def sanitize(self, data: dict) -> dict:
        return {k: v.strip() for k, v in data.items() if isinstance(v, str)}

def validate_schema(schema: dict):
    def decorator(func):
        validator = DataValidator(schema)
        def wrapper(*args, **kwargs):
            bound_args = args[0] if args else kwargs
            if not validator(bound_args):
                raise ValueError("Schema validation failed")
            return func(*args, **kwargs)
        return wrapper
    return decorator

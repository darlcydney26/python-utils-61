import re
from typing import Any, Callable, Dict

def validate_schema(data: Dict[str, Any], schema: Dict[str, Callable]) -> bool:
    """Checks if dictionary matches provided callable constraints."""
    return all(key in data and validator(data[key]) for key, validator in schema.items())

def email_format_check(email: str) -> bool:
    """Regex-based email pattern validation utility."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def range_checker(min_val: float, max_val: float) -> Callable[[float], bool]:
    """Factory for boundary value checking closures."""
    return lambda val: min_val <= val <= max_val

def type_enforcer(target_type: type) -> Callable[[Any], bool]:
    """Functional wrapper for strict type verification."""
    return lambda val: isinstance(val, target_type)

def compose_validators(*validators: Callable) -> Callable[[Any], bool]:
    """Logical conjunction of multiple validator functions."""
    return lambda val: all(v(val) for v in validators)

# Usage example for unusual pipeline validation
if __name__ == '__main__':
    user_schema = {
        "email": email_format_check,
        "age": range_checker(18, 99),
        "status": type_enforcer(bool)
    }
    data = {"email": "dev@test.io", "age": 25, "status": True}
    assert validate_schema(data, user_schema) is True
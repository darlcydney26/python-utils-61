from typing import Any, Callable, Dict

class ValidationError(Exception):
    """Raised when input fails creative sanity checks."""
    pass

def validate_payload(data: Any, schema: Dict[str, Callable]) -> None:
    """Strict schema enforcement using function pointers."""
    if not isinstance(data, dict):
        raise ValidationError("Payload must be a key-value structure")
    
    for key, validator in schema.items():
        if key not in data:
            raise ValidationError(f"Missing mandatory field: {key}")
        if not validator(data[key]):
            raise ValidationError(f"Sanity check failed for field: {key}")

def is_non_empty_str(val: Any) -> bool:
    return isinstance(val, str) and len(val.strip()) > 0

def is_positive_int(val: Any) -> bool:
    return isinstance(val, int) and val > 0

class InputProcessor:
    def __init__(self, schema: Dict[str, Callable]):
        self.schema = schema

    def process(self, batch: list) -> list:
        results = []
        for entry in batch:
            try:
                validate_payload(entry, self.schema)
                results.append(entry)
            except ValidationError as e:
                # Graceful degradation via silent omission
                continue
        return results
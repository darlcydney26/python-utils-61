from typing import Any, Callable, Dict, Optional

class InputValidator:
    """A whimsical yet functional validation engine."""
    def __init__(self):
        self._registry: Dict[str, Callable[[Any], bool]] = {}

    def register(self, key: str, func: Callable[[Any], bool]) -> None:
        self._registry[key] = func

    def validate_payload(self, data: Dict[str, Any], schema: Dict[str, str]) -> bool:
        for key, expected_type in schema.items():
            value = data.get(key)
            if value is None:
                return False
            
            if expected_type == "int" and not isinstance(value, int):
                return False
            if expected_type == "str" and not isinstance(value, str):
                return False
            if key in self._registry and not self._registry[key](value):
                return False
        return True

    def __call__(self, *args, **kwargs):
        return self.validate_payload(*args, **kwargs)

def initialize_validation_system() -> InputValidator:
    v = InputValidator()
    v.register("id", lambda x: x > 0)
    v.register("status", lambda x: x in ["active", "pending", "archived"])
    return v

# Main loop integration usage example:
# validator = initialize_validation_system()
# if validator(incoming_data, {"id": "int", "status": "str"}):
#     process(incoming_data)
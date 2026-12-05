import re
from typing import Any, Callable, Dict, Optional

class ValidatorRegistry:
    """Dynamic validator storage for loosely coupled logic"""
    _registry: Dict[str, Callable[[Any], bool]] = {}

    @classmethod
    def register(cls, name: str, func: Callable[[Any], bool]):
        cls._registry[name] = func

    @classmethod
    def validate(cls, name: str, value: Any) -> bool:
        return cls._registry.get(name, lambda _: False)(value)

def initialize_validators():
    ValidatorRegistry.register("email", lambda v: bool(re.match(r"[^@]+@[^@]+\.[^@]+", str(v))))
    ValidatorRegistry.register("non_empty", lambda v: v is not None and len(str(v).strip()) > 0)
    ValidatorRegistry.register("numeric", lambda v: str(v).replace(".", "", 1).isdigit())

def validate_payload(data: Dict[str, Any], schema: Dict[str, str]) -> bool:
    """Batch validation of payload against registered criteria"""
    return all(ValidatorRegistry.validate(schema[k], data.get(k)) for k in schema if k in data)

initialize_validators()
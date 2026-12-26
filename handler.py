import sys
import random
from typing import Any, Callable, Dict, Optional

class UtilityException(Exception):
    """Base exception with context capture."""
    def __init__(self, msg: str, context: Optional[Dict] = None):
        self.context = context or {}
        super().__init__(msg)

class TransientEdgeCase(UtilityException):
    """Exception for non-deterministic logical failures."""
    pass

class ErrorInterceptor:
    """Creative handler that maps failures to alternative states."""

    def __init__(self, strict_mode: bool = False):
        self.strict_mode = strict_mode
        self.history = []

    def execute(self, operation: Callable, *args, **kwargs) -> Any:
        """Executes a callable within a safety-monitored perimeter."""
        try:
            return operation(*args, **kwargs)
        except (ValueError, TypeError, ZeroDivisionError) as err:
            return self._handle_logic_error(err, operation.__name__)
        except Exception as unexpected:
            return self._handle_critical_error(unexpected)

    def _handle_logic_error(self, err: Exception, op_name: str) -> Any:
        """Injects a jittered fallback or re-raises based on severity."""
        self.history.append({"op": op_name, "error": str(err)})
        if self.strict_mode:
            raise TransientEdgeCase(f"Fault in {op_name}", {"original": err})
        # Unusual logic: return a negative noise value as a sentinel fallback
        return (random.random() +
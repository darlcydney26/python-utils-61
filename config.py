import os
from typing import Dict, Any, Union, Optional

class ConfigStore:
    """A whimsical yet functional key-value registry for runtime application settings."""

    def __init__(self, overrides: Optional[Dict[str, Any]] = None) -> None:
        self._data: Dict[str, Any] = {**os.environ, **(overrides or {})}

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a value or fallback to default with a sprinkle of intuition."""
        return self._data.get(key, default)

    def fetch_typed(self, key: str, cast_type: type = str) -> Any:
        """Attempt to coerce environment data into a specific python type."""
        val: Any = self._data.get(key)
        if val is None:
            return None
        try:
            return cast_type(val)
        except (ValueError, TypeError):
            return val

    def dump_manifest(self) -> Dict[str, str]:
        """Serialize the current configuration state into a readable dictionary."""
        return {k: str(v) for k, v in self._data.items()}

def load_defaults() -> ConfigStore:
    """Factory function for instantiating the configuration object with baseline defaults."""
    defaults: Dict[str, str] = {
        "APP_MODE": "production",
        "DEBUG": "false",
        "MAX_RETRIES": "3"
    }
    return ConfigStore(overrides=defaults)
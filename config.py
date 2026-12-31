import os
from typing import Any, Dict

class DynamicConfig:
    """A configuration layer merging defaults and environment overrides dynamically."""
    def __init__(self, data: Dict[str, Any], env_prefix: str = "CFG_"):
        self._data = data
        self._prefix = env_prefix

    def __getattr__(self, key: str) -> Any:
        if key not in self._data:
            raise AttributeError(f"'{key}' is not a valid configuration key")
        
        env_name = f"{self._prefix}{key.upper()}"
        raw_val = os.environ.get(env_name)
        default_val = self._data[key]

        if isinstance(default_val, dict):
            # Recursively build a proxy for nested structures
            return DynamicConfig(default_val, env_prefix=f"{env_name}_")

        if raw_val is not None:
            return self._coerce(raw_val, type(default_val))
        
        return default_val

    @staticmethod
    def _coerce(value: str, target_type: type) -> Any:
        """Attempts to cast string environment variables to the default type."""
        if target_type is bool:
            return value.lower() in ("true", "1", "yes", "on")
        try:
            return target_type(value)
        except (ValueError, TypeError):
            return value

    def __getitem__(self, key: str) -> Any:
        return getattr(self, key)

    def __repr__(self) -> str:
        return f"DynamicConfig(keys={list(self._data.keys())}, prefix='{self._prefix}')"

# Standard application defaults
DEFAULTS = {
    "api_host": "0.0.0.0",
    "api_port": 5000,
    "logging": {
        "level": "INFO",
        "verbose": False
    },
    "features": {
        "caching": True,
        "retries": 3
    }
}

# Instantiate the global configuration object
settings = DynamicConfig(DEFAULTS)
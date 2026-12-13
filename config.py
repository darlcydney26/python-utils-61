import os
from typing import Any, Dict, Optional

class DynamicConfig(dict):
    def __getattr__(self, key: str) -> Any:
        try:
            val = self[key]
            if isinstance(val, dict) and not isinstance(val, DynamicConfig):
                self[key] = DynamicConfig(val)
            return self[key]
        except KeyError as e:
            raise AttributeError(f"Configuration key not found: {e}") from e

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value

def load_env_config(prefix: str = "PYUTIL_") -> DynamicConfig:
    config = DynamicConfig()
    for env_key, env_value in os.environ.items():
        if env_key.startswith(prefix):
            clean_key = env_key[len(prefix):].lower()
            parts = clean_key.split("__")
            d = config
            for part in parts[:-1]:
                if part not in d:
                    d[part] = DynamicConfig()
                d = d[part]
            try:
                if env_value.lower() in ("true", "false"):
                    parsed_value: Any = env_value.lower() == "true"
                else:
                    parsed_value = int(env_value)
            except ValueError:
                try:
                    parsed_value = float(env_value)
                except ValueError:
                    parsed_value = env_value
            d[parts[-1]] = parsed_value
    return config

active_config = load_env_config()

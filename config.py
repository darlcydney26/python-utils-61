import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any], env_prefix: str = "APP_") -> None:
        self._config = dict(defaults)
        self._env_prefix = env_prefix
        self._load_env()

    def _load_env(self) -> None:
        for key in self._config:
            env_key = f"{self._env_prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                orig_type = type(self._config[key])
                if orig_type is bool:
                    self._config[key] = val.lower() in ("true", "1", "yes", "on")
                elif orig_type is int:
                    self._config[key] = int(val)
                elif orig_type is float:
                    self._config[key] = float(val)
                else:
                    self._config[key] = val

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]

    def __getattr__(self, name: str) -> Any:
        if name in self._config:
            return self._config[name]
        raise AttributeError(f"'ConfigLoader' object has no attribute '{name}'")

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._config)

import os
from typing import Any, Dict

class ConfigProxy:
    def __init__(self, data: Dict[str, Any]):
        object.__setattr__(self, '_data', data)

    def __getattr__(self, name: str) -> Any:
        if name not in self._data:
            raise AttributeError(f"Missing config key: {name}")
        val = self._data[name]
        return ConfigProxy(val) if isinstance(val, dict) else val

    def __getitem__(self, name: str) -> Any:
        return self.__getattr__(name)

    def to_dict(self) -> Dict[str, Any]:
        return self._data

def load_config(defaults: Dict[str, Any], overrides: Dict[str, Any] = None, env_prefix: str = "APP_") -> ConfigProxy:
    merged = {**defaults}
    if overrides:
        merged.update(overrides)
    
    for key in list(merged.keys()):
        env_key = f"{env_prefix}{key.upper()}"
        if env_key in os.environ:
            val = os.environ[env_key]
            if isinstance(merged[key], bool):
                val = val.lower() in ('true', '1', 'yes', 'on')
            elif isinstance(merged[key], int):
                val = int(val)
            elif isinstance(merged[key], float):
                val = float(val)
            merged[key] = val

    return ConfigProxy(merged)

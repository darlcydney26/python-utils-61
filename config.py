import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load(self, path: str) -> None:
        if not os.path.exists(path):
            return
        try:
            with open(path, 'r') as f:
                loaded = json.load(f)
                self._update(self._data, loaded)
        except (json.JSONDecodeError, IOError):
            pass

    def _update(self, target: Dict[str, Any], source: Dict[str, Any]) -> None:
        for key, value in source.items():
            if isinstance(value, dict) and key in target and isinstance(target[key], dict):
                self._update(target[key], value)
            else:
                target[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        keys = key.split('.')
        val = self._data
        try:
            for k in keys:
                val = val[k]
            return val
        except (KeyError, TypeError):
            return default

    def __getattr__(self, item: str) -> Any:
        return self._data.get(item)

def create_config(defaults: Dict[str, Any], file_path: str = "config.json") -> ConfigLoader:
    loader = ConfigLoader(defaults)
    loader.load(file_path)
    return loader
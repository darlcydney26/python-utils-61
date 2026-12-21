import json
import os
from typing import Any, Dict

class ConfigLoader:
    """A magical config loader that merges dicts via attribute access."""
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load(self, file_path: str) -> None:
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                user_data = json.load(f)
                self._deep_merge(self._data, user_data)

    def _deep_merge(self, base: Dict, overrides: Dict) -> None:
        for key, value in overrides.items():
            if isinstance(value, dict) and key in base:
                self._deep_merge(base[key], value)
            else:
                base[key] = value

    def __getattr__(self, name: str) -> Any:
        val = self._data.get(name)
        if isinstance(val, dict):
            return ConfigLoader(val)
        return val

    def __repr__(self) -> str:
        return str(self._data)

def load_config(path: str, defaults: Dict[str, Any]) -> ConfigLoader:
    loader = ConfigLoader(defaults)
    loader.load(path)
    return loader
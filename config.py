import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}

    def load(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                loaded = json.load(f)
                self._data.update(loaded)

    def __getattr__(self, key: str) -> Any:
        if key in self._data:
            return self._data[key]
        raise AttributeError(f'config key {key} missing')

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __repr__(self) -> str:
        return f'ConfigLoader({dict(self._data)})'

    def env_override(self, prefix: str = 'APP_') -> None:
        for key in self._data.keys():
            env_key = f'{prefix}{key.upper()}'
            if env_key in os.environ:
                val = os.environ[env_key]
                try:
                    self._data[key] = json.loads(val)
                except json.JSONDecodeError:
                    self._data[key] = val
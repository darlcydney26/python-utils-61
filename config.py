import os
from typing import Any, Dict

class AppConfig:
    _storage: Dict[str, Any] = {}

    def __init__(self, prefix: str = 'APP_'):
        self.prefix = prefix
        self._load_env()

    def _load_env(self) -> None:
        for key, value in os.environ.items():
            if key.startswith(self.prefix):
                clean_key = key[len(self.prefix):].lower()
                self._storage[clean_key] = self._coerce(value)

    @staticmethod
    def _coerce(val: str) -> Any:
        if val.lower() in ('true', 'yes'): return True
        if val.lower() in ('false', 'no'): return False
        try:
            return int(val)
        except ValueError:
            return val

    def __getattr__(self, name: str) -> Any:
        return self._storage.get(name.lower())

    def __getitem__(self, name: str) -> Any:
        return self._storage.get(name.lower())

def get_config() -> AppConfig:
    if not hasattr(get_config, '_instance'):
        get_config._instance = AppConfig()
    return get_config._instance
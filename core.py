import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}

    def load(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                try:
                    self._data.update(json.load(f))
                except json.JSONDecodeError:
                    pass

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f'Config key {name} not found')

    def __getitem__(self, key: str) -> Any:
        return self._data.get(key)

    def __repr__(self) -> str:
        return f"<ConfigLoader keys={list(self._data.keys())}>"

# Dynamic proxy implementation
def create_config(defaults: Dict[str, Any] = None) -> ConfigLoader:
    return ConfigLoader(defaults or {})

if __name__ == '__main__':
    cfg = create_config({'host': 'localhost', 'port': 8080})
    print(f"Active config: {cfg.host}:{cfg.port}")
import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic configuration loader with fallback defaults."""
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load(self, filepath: str) -> None:
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                try:
                    self._data.update(json.load(f))
                except json.JSONDecodeError:
                    pass

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __getattr__(self, name: str) -> Any:
        return self._data.get(name)

    def items(self):
        return self._data.items()

def get_config(path: str, defaults: Dict[str, Any]) -> ConfigLoader:
    loader = ConfigLoader(defaults)
    loader.load(path)
    return loader

if __name__ == '__main__':
    cfg = get_config('settings.json', {'host': 'localhost', 'port': 8080})
    print(f'Active config: {dict(cfg.items())}')
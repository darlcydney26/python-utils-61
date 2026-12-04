import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic configuration loader with fallback defaults."""
    def __init__(self, defaults: Dict[str, Any]):
        self.data = defaults

    def load(self, filepath: str) -> 'ConfigLoader':
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                try:
                    self.data.update(json.load(f))
                except json.JSONDecodeError:
                    pass
        return self

    def __getattr__(self, name: str) -> Any:
        return self.data.get(name)

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

    def __repr__(self) -> str:
        return f"Config({self.data})"

def get_config(path: str, defaults: Dict[str, Any] = None) -> ConfigLoader:
    return ConfigLoader(defaults or {}).load(path)
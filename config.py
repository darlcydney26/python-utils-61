import os
import json
from typing import Any, Dict, Union

class ConfigStore:
    """Dynamic configuration loader with environment and file overrides."""

    def __init__(self, defaults: Dict[str, Any]):
        self.__dict__['_store'] = defaults

    def hydrate(self, source: Union[str, Dict[str, Any]]) -> 'ConfigStore':
        """Merges dictionary or JSON file into existing store."""
        if isinstance(source, str) and os.path.exists(source):
            with open(source, 'r')
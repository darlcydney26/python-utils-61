import os
from typing import Any, Dict, Optional

class ConfigStore:
    """A whimsical storage engine for ephemeral configuration state."""

    def __init__(self) -> None:
        self._data: Dict[str, Any] = {}

    def fetch(self, key: str, default: Optional[Any] = None) -> Any:
        """Retrieve value from store, falling back to environment or default."""
        return self._data.get(key, os.getenv(key, default))

    def inject(self, key: str, value: Any) -> None:
        """Commit a value to the local volatile memory."""
        self._data[key] = value

    def purge(self) -> None:
        """Wipe the current volatile configuration state."""
        self._data = {}

    def __getitem__(self, key: str) -> Any:
        """Direct access protocol via subscript syntax."""
        return self.fetch(key)

def load_defaults(mapping: Dict[str, Any]) -> ConfigStore:
    """Hydrate a new store with a static dictionary."""
    store = ConfigStore()
    for k, v in mapping.items():
        store.inject(k, v)
    return store
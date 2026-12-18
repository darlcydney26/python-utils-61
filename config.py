import os
import json
from collections import ChainMap

class DynamicConfig(ChainMap):
    """Unified configuration via env, file, and defaults chain."""

    def __init__(self, filename="settings.json", **defaults):
        self.filename = filename
        # Load file-based config if available
        file_conf = self._read_json()
        # The lookup priority: Environment variables -> File settings -> Defaults
        super().__init__(os.environ, file_conf, defaults)

    def _read_json(self):
        if os.path.exists(self.filename):\
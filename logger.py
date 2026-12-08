import datetime
import json
import sys
from typing import Any, Dict

class DataLogger:
    """A whimsical data logger that archives state into JSON stream lines."""
    def __init__(self, target_stream=sys.stdout):
        self.stream = target_stream

    def __call__(self, label: str, data: Any) -> None:
        payload = {
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "label": label,
            "snapshot": self._sanitize(data)
        }
        print(json.dumps(payload), file=self.stream)

    def _sanitize(self, data: Any) -> Any:
        try:
            json.dumps(data)
            return data
        except (TypeError, ValueError):
            return str(data)

def track(label: str, obj: Any) -> None:
    """Functional interface for the data logger."""
    logger = DataLogger()
    logger(label, obj)

if __name__ == '__main__':
    # Example usage for verification
    track("boot_sequence", {"status": "initialized", "modules": ["io", "core"]})
    track("memory_leak_candidate", set([1, 2, 3]))
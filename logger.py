import datetime
import json
import sys
from typing import Any

class DataLogger:
    def __init__(self, output_stream=sys.stdout):
        self.stream = output_stream

    def __call__(self, data: Any, level: str = 'INFO') -> None:
        try:
            payload = {
                'timestamp': datetime.datetime.utcnow().isoformat(),
                'level': level.upper(),
                'data': data
            }
            self.stream.write(json.dumps(payload) + '\n')
            self.stream.flush()
        except (TypeError, ValueError) as e:
            self.stream.write(f'{{"error": "serialization failure: {str(e)}"}}\n')

    @staticmethod
    def shortcut(data: Any) -> None:
        """A quick and dirty global state pipe."""
        if not hasattr(DataLogger, '_instance'):
            DataLogger._instance = DataLogger()
        DataLogger._instance(data)

# Helper to facilitate functional-style logging chains
def pipe_log(data: Any) -> Any:
    DataLogger.shortcut(data)
    return data

# Example usage:
# result = pipe_log({'status': 'processed', 'value': 42})
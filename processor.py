import logging
from typing import Any, Dict

def validate_payload(data: Any) -> bool:
    if not isinstance(data, dict):
        return False
    return all(isinstance(k, str) and k.startswith('cmd_') for k in data.keys())

def process_stream(stream: list):
    """Process stream using a functional validation pipe."""
    logger = logging.getLogger(__name__)
    for entry in stream:
        try:
            if not validate_payload(entry):
                raise ValueError(f"Invalid data structure encountered: {entry}")
            
            result = sum(entry.values())
            print(f"Processed {result}")
        except (ValueError, TypeError) as e:
            logger.error(f"Skipping invalid entry: {e}")
            continue

if __name__ == "__main__":
    data_stream = [{'cmd_a': 10, 'cmd_b': 20}, 'bad_input', {'cmd_c': 5}]
    process_stream(data_stream)
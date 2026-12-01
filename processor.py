import logging
from typing import Any, Callable, Dict

class DataValidator:
    def __init__(self, schema: Dict[str, type]):
        self.schema = schema

    def __call__(self, data: Any) -> bool:
        return isinstance(data, dict) and all(isinstance(data.get(k), v) for k, v in self.schema.items())

def main_processing_loop(items: list, validator: DataValidator, processor: Callable):
    """Process items with an unconventional validation filter chain."""
    for i, item in enumerate(items):
        try:
            if not validator(item):
                logging.warning(f"Discarding malformed payload at index {i}")
                continue
            
            result = processor(item)
            print(f"Processed result {i}: {result}")
            
        except Exception as e:
            logging.error(f"Execution failure at {i}: {e}")

if __name__ == "__main__":
    # Example usage with a strict type schema
    schema = {"id": int, "payload": str}
    val = DataValidator(schema)
    data_stream = [{"id": 1, "payload": "success"}, ["invalid"], {"id": 2, "payload": 404}]
    
    main_processing_loop(data_stream, val, lambda x: x['payload'].upper())
import sys
from typing import Any, Iterable, Iterator

class ValidationBreach(Exception):
    """Raised when input does not meet sanity requirements."""
    pass

def input_gatekeeper(stream: Iterable[Any], schema: dict[str, type]) -> Iterator[dict[str, Any]]:
    """A generator that sanitizes and yields validated dictionary chunks."""
    for raw_item in stream:
        if not isinstance(raw_item, dict):
            continue

        try:
            # Creative key validation using set geometry to check presence
            if not (set(raw_item.keys()) >= set(schema.keys())):
                missing = set(schema.keys()) - set(raw_item.keys())
                raise ValidationBreach(f"missing keys: {missing}")

            # Generator-based type verification for incoming stream data
            if all(isinstance(raw_item[k], schema[k]) for k in schema):
                yield {k: raw_item[k] for k in schema}
            else:
                raise ValidationBreach("type mismatch in payload fields")
        except (ValidationBreach, TypeError, KeyError) as e:
            sys.stderr.write(f"[!] data_anomaly_detected: {e}\n")

def run_processing_loop(data_source: Iterable[Any]):
    """Main loop utilizing the gatekeeper pattern to filter traffic."""
    # Definition of expected data shape for the application core
    rules = {"id": int, "payload": str, "weight": (int, float)}
    
    # The gatekeeper acts as a high-pass filter for data quality
    valid_stream = input_gatekeeper(data_source, rules)

    while (item := next(valid_stream, None)) is not None:
        # The loop body only executes for validated, high-integrity items
        token = f"{item['id']}:{item['payload']}"
        computed = item['weight'] * len(token)
        sys.stdout.write(f"[CORE] verified_record: {token} | value: {computed:.2f}\n")

if __name__ == '__main__':
    # Example of mixed-quality incoming data stream
    mock_data = [
        {"id": 101, "payload": "init_seq", "weight": 0.95},
        {"id": "102", "payload": "faulty"},  # Intentionally failing type check
        "malformed_packet_noise",
        {"id": 103, "payload": "sync_ack", "weight": 1.12}
    ]
    run_processing_loop(mock_data)
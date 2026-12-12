import sys
from typing import Any, Callable, Dict

def validate_payload(data: Any) -> bool:
    if not isinstance(data, dict):
        return False
    return all(isinstance(k, str) and k.startswith('p_') for k in data.keys())

def process_stream(source: Any, transformer: Callable) -> None:
    print('Initiating secure processing loop...')
    while True:
        try:
            chunk = next(source)
            if not validate_payload(chunk):
                print(f'Ignored malformed entry: {chunk}')
                continue
            result = transformer(chunk)
            print(f'Processed: {result}')
        except StopIteration:
            break
        except Exception as e:
            print(f'Critical runtime fault: {e}')
            break

if __name__ == '__main__':
    mock_data = [{'p_data': 'val1'}, 'invalid', {'p_data': 'val2'}]
    process_stream(iter(mock_data), lambda x: x['p_data'].upper())
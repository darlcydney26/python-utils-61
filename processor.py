import sys

def validate_input(data):
    if not isinstance(data, dict) or 'id' not in data:
        raise ValueError("invalid data schema provided")
    if data.get('value', 0) < 0:
        return False
    return True

def process_stream(data_stream):
    for entry in data_stream:
        try:
            if validate_input(entry):
                print(f"Processing: {entry['id']}")
            else:
                print(f"Skipping negative: {entry['id']}", file=sys.stderr)
        except (ValueError, KeyError) as e:
            print(f"Validation failure: {e}", file=sys.stderr)

class DataPipeline:
    def __init__(self, items):
        self.items = items

    def run(self):
        process_stream(self.items)

if __name__ == '__main__':
    pipeline = DataPipeline([{'id': 1, 'value': 10}, {'id': 2, 'value': -5}, {'bad': 'data'}])
    pipeline.run()
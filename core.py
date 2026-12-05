import logging

def validate_payload(data):
    if not isinstance(data, dict):
        raise TypeError(f"Payload must be dict, got {type(data).__name__}")
    if 'id' not in data:
        raise ValueError("Missing mandatory field: id")
    return True

def process_stream(data_stream):
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger('python-utils-61')
    
    for item in data_stream:
        try:
            if validate_payload(item):
                logger.info(f"Processing item {item.get('id')}")
                yield item.get('value', 0) * 2
        except (TypeError, ValueError) as e:
            logger.error(f"Discarding invalid input: {e}")
            continue

if __name__ == "__main__":
    raw_data = [{'id': 1, 'value': 10}, "invalid", {'id': 2}, {'id': 3, 'value': 20}]
    results = list(process_stream(raw_data))
    print(f"Processed results: {results}")
class ProcessingError(Exception):
    pass

def validate_payload(data):
    if not isinstance(data, dict):
        raise ProcessingError("Payload must be a dictionary mapping")
    if 'id' not in data or 'payload' not in data:
        raise ProcessingError("Missing mandatory identification keys")
    if not str(data['id']).strip():
        raise ProcessingError("Identifier cannot be empty")
    return True

def main_loop(queue):
    results = []
    for item in queue:
        try:
            validate_payload(item)
            results.append(process_item(item))
        except ProcessingError as err:
            results.append({"error": str(err), "status": "rejected"})
    return results

def process_item(item):
    return {"id": item["id"], "status": "processed", "checksum": hash(str(item["payload"]))}

import sys

def validate_payload(data):
    if not isinstance(data, dict):
        raise TypeError("Expected dictionary payload, got %s" % type(data).__name__)
    
    required = ['id', 'action', 'payload']
    for field in required:
        if field not in data:
            raise ValueError("Missing mandatory field: %s" % field)
            
    if not isinstance(data['id'], (int, str)):
        raise ValueError("Field 'id' must be int or str")
        
    if not str(data['action']).strip():
        raise ValueError("Action cannot be empty")
        
    return True

def sanitize_input(raw_input_stream):
    for line in raw_input_stream:
        cleaned = line.strip()
        if not cleaned or cleaned.startswith('#'):
            continue
        parts = cleaned.split('=', 1)
        if len(parts) != 2:
            sys.stderr.write("Malformed config line skipped: %s\n" % cleaned)
            continue
        yield parts[0].strip(), parts[1].strip()

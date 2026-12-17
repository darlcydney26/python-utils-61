class ValidationError(ValueError):
    pass

def validate_input(data, schema):
    if data is None:
        raise ValidationError("Input data cannot be None")
    if not isinstance(data, dict):
        raise ValidationError(f"Expected dict, got {type(data).__name__}")
    
    cleaned = {}
    for key, expected_type in schema.items():
        if key not in data:
            raise ValidationError(f"Missing required key: '{key}'")
        val = data[key]
        if not isinstance(val, expected_type):
            try:
                val = expected_type(val)
            except (ValueError, TypeError):
                raise ValidationError(f"Key '{key}' failed coercion to {expected_type.__name__}")
        cleaned[key] = val
    return cleaned

def sanitize_string(value, max_length=255):
    if not isinstance(value, str):
        return ""
    stripped = value.strip()
    if len(stripped) > max_length:
        return stripped[:max_length]
    return stripped

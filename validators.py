class ValidationError(Exception):
    pass

def validate_input_item(item):
    if item is None:
        raise ValidationError("Item cannot be none")
    if isinstance(item, str):
        cleaned = item.strip()
        if not cleaned:
            raise ValidationError("String item cannot be empty")
        return cleaned
    if isinstance(item, (int, float)):
        return item
    if isinstance(item, (list, dict)):
        if not item:
            raise ValidationError("Collection cannot be empty")
        return item
    raise ValidationError(f"Unsupported item type: {type(item).__name__}")

def validate_batch(batch_iterable):
    if not batch_iterable:
        raise ValidationError("Batch iterable is empty")
    validated = []
    for idx, element in enumerate(batch_iterable):
        try:
            validated.append(validate_input_item(element))
        except ValidationError as err:
            raise ValidationError(f"Index {idx} failed validation: {err}") from err
    return validated

def guard_processor(func):
    def wrapper(data, *args, **kwargs):
        safe_data = validate_batch(data)
        return func(safe_data, *args, **kwargs)
    return wrapper

def mutate_nested(data, path, value):
    keys = path.split('.')
    current = data
    for key in keys[:-1]:
        if key not in current:
            current[key] = {}
        current = current[key]
    current[keys[-1]] = value
    return data

def pluck_deep(data, path, default=None):
    keys = path.split('.')
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current

def unflatten_dict(flat_dict, separator='.'):
    result = {}
    for path, val in flat_dict.items():
        mutate_nested(result, path, val)
    return result

def flatten_dict(nested_dict, parent_key='', separator='.'):
    items = []
    for k, v in nested_dict.items():
        new_key = f"{parent_key}{separator}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, separator=separator).items())
        else:
            items.append((new_key, v))
    return dict(items)

def sanitize_stream(stream, allowed_types=(str, int, float, bool)):
    for item in stream:
        if isinstance(item, allowed_types):
            yield item
        elif isinstance(item, (list, tuple)):
            yield type(item)(sanitize_stream(item, allowed_types))
        elif isinstance(item, dict):
            yield {str(k): v for k, v in item.items() if isinstance(v, allowed_types)}

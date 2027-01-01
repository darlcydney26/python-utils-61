from collections.abc import Mapping

class DataMutator:
    def __init__(self, data):
        self._data = data

    def __getitem__(self, key):
        val = self._data[key]
        return DataMutator(val) if isinstance(val, (dict, list)) else val

    def __getattr__(self, name):
        if isinstance(self._data, Mapping) and name in self._data:
            return self[name]
        raise AttributeError(f"No such element: {name}")

    def unwrap(self):
        return self._data

def morph_dict(data, func, depth=0):
    if isinstance(data, Mapping):
        return {k: morph_dict(func(k, v), func, depth + 1) for k, v in data.items()}
    elif isinstance(data, list):
        return [morph_dict(func(None, item), func, depth + 1) for item in data]
    return data

def flatten_deep(nested, parent_key='', sep='.'):
    items = []
    for k, v in nested.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, Mapping):
            items.extend(flatten_deep(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def pocket_knife(data):
    return DataMutator(data)
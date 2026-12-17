from collections.abc import Mapping, Sequence

class DeepPlumber:
    def __init__(self, data):
        self.data = data

    def __getattr__(self, name):
        if isinstance(self.data, Mapping) and name in self.data:
            return DeepPlumber(self.data[name])
        raise AttributeError(f"Key or attribute '{name}' not found")

    def __getitem__(self, key):
        return DeepPlumber(self.data[key])

    def unwrap(self):
        return self.data

def morph_keys(obj, transformer):
    if isinstance(obj, Mapping):
        return {transformer(k): morph_keys(v, transformer) for k, v in obj.items()}
    elif isinstance(obj, Sequence) and not isinstance(obj, (str, bytes)):
        return [morph_keys(item, transformer) for item in obj]
    return obj

def batch_bleed(iterable, size):
    iterator = iter(iterable)
    while True:
        batch = [item for _, item in zip(range(size), iterator)]
        if not batch:
            break
        yield batch

def compact_dict(obj):
    if isinstance(obj, Mapping):
        return {k: compact_dict(v) for k, v in obj.items() if v is not None}
    elif isinstance(obj, Sequence) and not isinstance(obj, (str, bytes)):
        return [compact_dict(x) for x in obj if x is not None]
    return obj

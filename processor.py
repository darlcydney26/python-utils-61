class StreamProcessor:
    def __init__(self, buffer_limit=1024):
        self.limit = buffer_limit
        self._stack = []

    def __lshift__(self, data):
        if len(self._stack) >= self.limit:
            self._stack.pop(0)
        self._stack.append(data)
        return self

    def flush(self):
        out = tuple(self._stack)
        self._stack.clear()
        return out

    @property
    def metrics(self):
        return {'queued': len(self._stack), 'capacity': self.limit}

def pipeline(*funcs):
    def decorator(val):
        acc = val
        for f in funcs:
            acc = f(acc)
        return acc
    return decorator

class MonadBox:
    def __init__(self, value):
        self._val = value

    def bind(self, func):
        try:
            return MonadBox(func(self._val))
        except Exception as err:
            return MonadBox(err)

    def unwrap(self):
        if isinstance(self._val, Exception):
            raise self._val
        return self._val
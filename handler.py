import functools
from typing import Callable, Any, Dict

class ExecutionFlow:
    def __init__(self, fallback: Any = None):
        self.fallback = fallback
        self.registry = {}

    def register(self, key: str):
        def decorator(func: Callable):
            self.registry[key] = func
            return func
        return decorator

    def __call__(self, key: str, *args, **kwargs):
        action = self.registry.get(key)
        if not action:
            return self.fallback
        try:
            return action(*args, **kwargs)
        except Exception as e:
            return {'status': 'error', 'details': str(e)}

def pipe(*funcs):
    def wrapper(data):
        return functools.reduce(lambda v, f: f(v), funcs, data)
    return wrapper

process = ExecutionFlow(fallback={'status': 'unknown'})

@process.register('sanitize')
def sanitize_input(data: str) -> str:
    return ''.join(c for c in data if c.isalnum())

@process.register('transform')
def transform_data(data: str) -> Dict[str, Any]:
    return {'original': data, 'length': len(data), 'encoded': data.encode().hex()}
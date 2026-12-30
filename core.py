import sys
import functools

class PipelineMeta(type):
    def __new__(cls, name, bases, attrs):
        stages = [v for k, v in sorted(attrs.items()) if k.startswith('stage_')]
        attrs['_execution_stages'] = stages
        return super().__new__(cls, name, bases, attrs)

class DataPipeline(metaclass=PipelineMeta):
    def __init__(self, initial_data):
        self.data = initial_data

    def process(self):
        for stage in self._execution_stages:
            self.data = stage(self)
        return self.data

def stage(func):
    @functools.wraps(func)
    def wrapper(self):
        return func(self, self.data)
    wrapper.is_stage = True
    return wrapper

def compose(*functions):
    return functools.reduce(lambda f, g: lambda x: f(g(x)), functions, lambda x: x)

def memoize_with_ttl(ttl_seconds):
    def decorator(func):
        cache = {}
        @functools.wraps(func)
        def wrapped(*args, **kwargs):
            import time
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in cache:
                val, timestamp = cache[key]
                if now - timestamp < ttl_seconds:
                    return val
            val = func(*args, **kwargs)
            cache[key] = (val, now)
            return val
        return wrapped
    return decorator

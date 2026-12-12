import functools
from typing import Any, Callable, Dict, List, Union

class DataFlux:
    def __init__(self, pipeline: List[Callable] = None):
        self.pipeline = pipeline or []

    def add_step(self, func: Callable):
        self.pipeline.append(func)
        return self

    def execute(self, data: Any) -> Any:
        return functools.reduce(lambda acc, f: f(acc), self.pipeline, data)

def sanitize_payload(data: Union[Dict, List]) -> Union[Dict, List]:
    if isinstance(data, dict):
        return {str(k).strip().lower(): sanitize_payload(v) for k, v in data.items()}
    if isinstance(data, list):
        return [sanitize_payload(i) for i in data]
    return str(data).strip()

def batch_process(data_list: List[Any], transform: Callable) -> List[Any]:
    return list(map(transform, data_list))

def structure_enforcer(schema: Dict[str, type]) -> Callable:
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if not isinstance(result, dict):
                raise ValueError('Output must be a dictionary')
            for key, expected_type in schema.items():
                if not isinstance(result.get(key), expected_type):
                    result[key] = expected_type()
            return result
        return wrapper
    return decorator
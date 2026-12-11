import time
import functools
import random
from typing import Callable, Any

def retry_operation(max_attempts: int = 3, base_delay: float = 1.0, jitter: bool = True):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt == max_attempts - 1:
                        break
                    
                    sleep_time = base_delay * (2 ** attempt)
                    if jitter:
                        sleep_time *= (0.5 + random.random())
                    
                    time.sleep(sleep_time)
            raise last_exception
        return wrapper
    return decorator

@retry_operation(max_attempts=3, base_delay=0.5)
def fetch_network_data(url: str):
    import urllib.request
    with urllib.request.urlopen(url, timeout=5) as response:
        return response.read().decode('utf-8')

import time
import random
from functools import wraps

def retry_network_call(max_retries=3, delay=1.0, backoff=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    if attempt == max_retries - 1:
                        raise e
                    time.sleep(current_delay + random.uniform(0, 0.1))
                    current_delay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

def execute_with_fallback(func, fallback_value=None):
    @retry_network_call(max_retries=2)
    def managed_call():
        return func()
    
    try:
        return managed_call()
    except Exception:
        return fallback_value
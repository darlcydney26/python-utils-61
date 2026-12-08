import time
import functools
import random
from typing import Callable, Any, Type

def retry(exceptions: tuple[Type[Exception], ...] = (Exception,), 
          attempts: int = 3, 
          delay: float = 1.0, 
          backoff: float = 2.0) -> Callable:
    """ decorator for exponential backoff network retries """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if i == attempts - 1:
                        raise e
                    time.sleep(current_delay + random.uniform(0, 0.1))
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

# Example usage for network calls
@retry(exceptions=(ConnectionError, TimeoutError), attempts=4)
def fetch_data(url: str) -> str:
    import urllib.request
    with urllib.request.urlopen(url, timeout=5) as response:
        return response.read().decode('utf-8')
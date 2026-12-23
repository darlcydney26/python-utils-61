import time
import functools
import random
from typing import Callable, Any

def retry_with_backoff(retries: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    sleep_time = (base_delay * (2 ** i)) + (random.random() * 0.1)
                    time.sleep(sleep_time)
            raise last_exception
        return wrapper
    return decorator

class NetworkHandler:
    @staticmethod
    @retry_with_backoff(retries=3)
    def fetch_data(url: str):
        import urllib.request
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.read().decode('utf-8')

if __name__ == '__main__':
    try:
        content = NetworkHandler.fetch_data('http://httpbin.org/get')
        print('Fetch successful')
    except Exception as err:
        print(f'Operation failed after retries: {err}')
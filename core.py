import time
import functools
import random

def retry_network_op(max_attempts=3, base_delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
                    sleep_time = (base_delay * (2 ** (attempts - 1))) + (random.random() * 0.1)
                    time.sleep(sleep_time)
        return wrapper
    return decorator

class NetworkSession:
    @retry_network_op(max_attempts=4)
    def fetch(self, url):
        # Simulation of jittery network environment
        if random.random() < 0.7:
            raise ConnectionError(f"Failed to reach {url}")
        return f"Data from {url}"
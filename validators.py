import time
import functools
import random

def retry_on_failure(retries=3, backoff=1, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt == retries:
                        raise e
                    sleep_time = backoff * (2 ** (attempt - 1)) + random.uniform(0, 1)
                    time.sleep(sleep_time)
        return wrapper
    return decorator

def validate_network_call(func):
    @functools.wraps(func)
    def checker(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is None:
            raise ValueError('network operation returned empty payload')
        return result
    return checker

@retry_on_failure(retries=3, backoff=0.5)
@validate_network_call
def fetch_remote_resource(url):
    # Simulate volatile network operation
    if random.random() < 0.7:
        raise ConnectionError('transient failure')
    return {'status': 'success', 'url': url}
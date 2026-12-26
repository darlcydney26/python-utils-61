import time
import functools
import random

def retry(exceptions, tries=3, delay=1, backoff=2, jitter=0.1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            mtries, mdelay = tries, delay
            while mtries > 1:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    msg = f'{e}, Retrying in {mdelay} seconds...'
                    print(msg)
                    time.sleep(mdelay + random.uniform(0, jitter))
                    mtries -= 1
                    mdelay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

class ExponentialBackoffIterator:
    def __init__(self, initial=1, factor=2, max_delay=60):
        self.current = initial
        self.factor = factor
        self.max_delay = max_delay

    def __iter__(self):
        return self

    def __next__(self):
        val = self.current
        self.current = min(self.current * self.factor, self.max_delay)
        return val
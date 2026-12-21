import time
from functools import wraps

def retry(retries=3, delay=1, backoff=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            mtries, mdelay = retries, delay
            while mtries > 1:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    time.sleep(mdelay)
                    mtries -= 1
                    mdelay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

@retry(retries=4, delay=0.5)
def fetch_network_resource(url):
    import urllib.request
    with urllib.request.urlopen(url) as response:
        return response.read()

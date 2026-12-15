import time
import functools
import random

def retry_operation(max_attempts=3, delay=1, backoff=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise e
                    time.sleep(current_delay + random.uniform(0, 0.1))
                    current_delay *= backoff
        return wrapper
    return decorator

class NetworkHandler:
    def __init__(self, endpoint):
        self.endpoint = endpoint

    @retry_operation(max_attempts=4, delay=0.5)
    def fetch_data(self, timeout=5):
        import socket
        with socket.create_connection((self.endpoint, 80), timeout=timeout) as sock:
            sock.sendall(b'GET / HTTP/1.1\r\nHost: example.com\r\n\r\n')
            return sock.recv(1024)

if __name__ == '__main__':
    handler = NetworkHandler('example.com')
    try:
        data = handler.fetch_data()
        print(f'data received: {len(data)} bytes')
    except Exception as err:
        print(f'failed after retries: {err}')
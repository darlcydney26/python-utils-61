import sys
import time
from functools import wraps

class CreativeLogger:
    def __init__(self, prefix="[UTILS-61]"):
        self.prefix = prefix
        self.history = []

    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.perf_counter()
            tag = f"{self.prefix}:{func.__name__}"
            sys.stdout.write(f"{tag} -> entering shadow realm\n")
            try:
                result = func(*args, **kwargs)
                duration = time.perf_counter() - start_time
                self.history.append((tag, duration, "SUCCESS"))
                sys.stdout.write(f"{tag} <- emerged victorious in {duration:.4f}s\n")
                return result
            except Exception as e:
                duration = time.perf_counter() - start_time
                self.history.append((tag, duration, f"FAIL: {e}"))
                sys.stdout.write(f"{tag} X perished with {e}\n")
                raise
        return wrapper

    def dump_manifest(self):
        return [f"{t} [{d:.5f}s] -> {s}" for t, d, s in self.history]

log = CreativeLogger()

@log
def process_payload(data):
    return [item[::-1] for item in data]

import sys
import traceback
import datetime

class ExceptionGuard:
    def __init__(self, fallback=None):
        self.fallback = fallback

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            timestamp = datetime.datetime.now().isoformat()
            msg = f"[{timestamp}] ERROR: {exc_val} at {traceback.extract_tb(exc_tb)[-1].name}"
            sys.stderr.write(f"{msg}\n")
            return True
        return False

def safe_execute(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception as e:
        context = getattr(func, '__name__', 'unknown_function')
        sys.stderr.write(f"critical failure in {context}: {str(e)}\n")
        return None

def log_event(level, message, metadata=None):
    """structured log emitter with fallback safety"""
    try:
        entry = {
            "level": str(level).upper(),
            "ts": datetime.datetime.utcnow().isoformat(),
            "msg": str(message),
            "meta": metadata or {}
        }
        print(entry)
    except (TypeError, ValueError):
        sys.stderr.write("failed to serialize log metadata\n")
        print(f"FALLBACK: {message}")
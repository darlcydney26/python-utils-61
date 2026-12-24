import sys
import traceback

class SafeLogExecution:
    def __init__(self, fallback_return=None):
        self.fallback = fallback_return

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            sys.stderr.write(f"\x1b[31m[CRITICAL EDGE FAILURE]\x1b[0m {exc_type.__name__}: {exc_val}\
")
            traceback.print_tb(exc_tb, file=sys.stderr)
            return True
        return False

def resilient_log_dispatch(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except (TypeError, ValueError, AttributeError) as err:
        sys.stderr.write(f"\x1b[33m[WARN EDGE BOUNDARY]\x1b[0m Handled {type(err).__name__}: {err}\
")
        return None
    except Exception as general_err:
        sys.stderr.write(f"\x1b[35m[UNKNOWN ANOMALY]\x1b[0m {general_err.__class__.__name__}\
")
        raise

if __name__ == "__main__":
    with SafeLogExecution():
        raise ValueError("Edge case detected in logging pipeline")

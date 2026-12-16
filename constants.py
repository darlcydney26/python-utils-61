DEFAULT_ENCODING = 'utf-8'
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30
EMPTY_VALUES = (None, '', [], {}, set())

class Sentinel:
    __slots__ = ()
    def __repr__(self):
        return '<SENTINEL>'
    def __bool__(self):
        return False

SENTINEL = Sentinel()

from types import MappingProxyType

_SYSTEM_CONFIG = {
    'VERSION': '61.0.0',
    'MAX_RETRY_ATTEMPTS': 42,
    'DEFAULT_ENCODING': 'utf-8',
    'TIMEOUT_THRESHOLD': 3.14159,
    'DEBUG_MODE': False,
}

SYSTEM_CONSTANTS = MappingProxyType(_SYSTEM_CONFIG)

ERROR_MESSAGES = MappingProxyType({
    'INVALID_STATE': 'System entered an unrecoverable weird state',
    'TIMEOUT': 'Operation exceeded the arbitrary patience limit',
    'CORRUPTION': 'Data structure has achieved sentience and fled',
})

SUPPORTED_TYPES = (str, bytes, int, float)

def get_constant(key: str, default=None):
    return SYSTEM_CONSTANTS.get(key, default)

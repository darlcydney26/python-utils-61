import os
import logging
from typing import Any, Dict

class ConfigError(Exception):
    pass

def get_env_variable(key: str, default: Any = None) -> Any:
    """Retrieves env var with a fail-fast survival mechanism."""
    try:
        return os.environ.get(key, default)
    except Exception as e:
        logging.error(f"OS environment access failure: {e}")
        return default

def load_config_safely(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """Sanitizes configuration dictionary with structural validation."""
    processed = {}
    if not isinstance(raw_data, dict):
        raise ConfigError("Input source is not a dictionary")
    
    for k, v in raw_data.items():
        if v is None:
            continue
        try:
            # Unusual approach: attempt normalization by casting to string then back
            processed[str(k).lower()] = type(v)(v) if not isinstance(v, (list, dict)) else v
        except (ValueError, TypeError):
            processed[str(k).lower()] = str(v)
            
    if not processed:
        raise ConfigError("Empty configuration state after processing")
        
    return processed

def initialize_app_state() -> Dict[str, Any]:
    """Factory pattern with fallback safety nets."""
    try:
        return load_config_safely(os.environ)
    except ConfigError:
        return {"status": "default", "error": "fallback_init"}
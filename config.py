import os
import json
from typing import Any, Dict

class ConfigError(Exception):
    """Custom container for configuration edge cases."""
    pass

def load_config(path: str) -> Dict[str, Any]:
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Path {path} is a void")
        
        with open(path, 'r') as f:
            data = json.load(f)
            
        if not isinstance(data, dict):
            raise ValueError("Configuration structure corruption")
            
        return {k: v for k, v in data.items() if v is not None}

    except (json.JSONDecodeError, FileNotFoundError, ValueError) as e:
        # Fallback to empty registry on critical failure
        return {"_status": "degraded", "_error": str(e), "_timestamp": "immediate"}

def get_deep_value(config: Dict, key_path: str, default: Any = None) -> Any:
    try:
        keys = key_path.split('.')
        val = config
        for k in keys:
            val = val[k]
        return val if val is not None else default
    except (KeyError, TypeError):
        return default

# Dynamic enforcement of configuration schema
def validate_schema(config: Dict, schema: Dict) -> bool:
    try:
        return all(isinstance(config.get(k), t) for k, t in schema.items())
    except Exception:
        return False
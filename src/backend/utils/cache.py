import hashlib
import json
from typing import Any, Dict

# Simple in-memory cache for Lab 9
CACHE: Dict[str, Any] = {}

def make_cache_key(func_name: str, *args, **kwargs):
    payload = json.dumps({
        "func": func_name,
        "args": args,
        "kwargs": kwargs
    }, sort_keys=True)

    return hashlib.md5(payload.encode()).hexdigest()

def cached(func):
    def wrapper(*args, **kwargs):
        key = make_cache_key(func.__name__, *args, **kwargs)

        # Check cache
        if key in CACHE:
            print(f"🔵 CACHE HIT — {func.__name__}")
            return CACHE[key]

        # Compute & store
        print(f"🟡 CACHE MISS — calling {func.__name__}")
        result = func(*args, **kwargs)
        CACHE[key] = result
        return result

    return wrapper


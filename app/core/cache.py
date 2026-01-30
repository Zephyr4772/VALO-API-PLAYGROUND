"""
In-Memory Cache
================
Simple TTL-based cache to replace Redis for development.
Can be swapped for Redis later without changing the interface.
"""
import time
from typing import Any, Optional
from functools import wraps


class InMemoryCache:
    """
    Simple in-memory cache with TTL (Time To Live).
    
    How it works:
    - Stores data in a Python dictionary
    - Each key has an expiry timestamp
    - When you get a key, it checks if it's expired
    - Expired keys are cleaned up on access
    
    Later, this can be replaced with Redis without changing the API.
    """
    
    def __init__(self):
        self._cache: dict[str, Any] = {}
        self._expiry: dict[str, float] = {}
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a value from cache.
        Returns None if key doesn't exist or is expired.
        """
        if key not in self._cache:
            return None
        
        # Check if expired
        if time.time() > self._expiry.get(key, 0):
            # Clean up expired key
            self.delete(key)
            return None
        
        return self._cache[key]
    
    def set(self, key: str, value: Any, ttl_seconds: int = 60) -> None:
        """
        Set a value in cache with TTL.
        
        Args:
            key: Cache key
            value: Value to store
            ttl_seconds: How long to keep it (default 60 seconds)
        """
        self._cache[key] = value
        self._expiry[key] = time.time() + ttl_seconds
    
    def delete(self, key: str) -> None:
        """Delete a key from cache."""
        self._cache.pop(key, None)
        self._expiry.pop(key, None)
    
    def clear(self) -> None:
        """Clear all cached data."""
        self._cache.clear()
        self._expiry.clear()
    
    def exists(self, key: str) -> bool:
        """Check if a non-expired key exists."""
        return self.get(key) is not None
    
    def cleanup_expired(self) -> int:
        """
        Remove all expired keys.
        Returns count of removed keys.
        """
        now = time.time()
        expired_keys = [
            key for key, expiry in self._expiry.items()
            if now > expiry
        ]
        for key in expired_keys:
            self.delete(key)
        return len(expired_keys)


# Global cache instance
cache = InMemoryCache()


def cached(ttl_seconds: int = 60, key_prefix: str = ""):
    """
    Decorator to cache function results.
    
    Usage:
        @cached(ttl_seconds=300, key_prefix="matches")
        def get_live_matches():
            # This will be cached for 5 minutes
            return fetch_from_api()
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Build cache key from function name and arguments
            cache_key = f"{key_prefix}:{func.__name__}"
            if args:
                cache_key += f":{':'.join(str(a) for a in args)}"
            if kwargs:
                cache_key += f":{':'.join(f'{k}={v}' for k, v in sorted(kwargs.items()))}"
            
            # Check cache first
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            # Call function and cache result
            result = func(*args, **kwargs)
            cache.set(cache_key, result, ttl_seconds)
            return result
        
        return wrapper
    return decorator


async def acached(ttl_seconds: int = 60, key_prefix: str = ""):
    """
    Async version of cached decorator.
    
    Usage:
        @acached(ttl_seconds=300, key_prefix="matches")
        async def get_live_matches():
            return await fetch_from_api()
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            cache_key = f"{key_prefix}:{func.__name__}"
            if args:
                cache_key += f":{':'.join(str(a) for a in args)}"
            if kwargs:
                cache_key += f":{':'.join(f'{k}={v}' for k, v in sorted(kwargs.items()))}"
            
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            result = await func(*args, **kwargs)
            cache.set(cache_key, result, ttl_seconds)
            return result
        
        return wrapper
    return decorator

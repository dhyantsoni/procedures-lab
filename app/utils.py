"""
Utility procedures student implement and test.
"""

from typing import Dict, Optional
import copy

def add(a: float, b: float) -> float:
    """
    Return a + b.
    """
    return a + b

def fib(n: int) -> int:
    """
    Return the n-th Fibonacci number with fib(0) == 0, fib(1) == 1.
    """
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

"""
Simple "database"
"""
_DB: Dict[str, Dict] = {}

def create_item(key: str, value: Dict) -> None:
    """
    Create or replace an item at key with value.
    """
    global _DB
    _DB[key] = copy.deepcopy(value)

def read_item(key: str) -> Optional[Dict]:
    """
    Return the stored value or None if missing.
    """
    if key in _DB:
        return copy.deepcopy(_DB[key])
    return None

def update_item(key: str, patch: Dict) -> bool:
    """
    Update a stored dictionary item with the keys/values from patch.
    Return True if item exists and was updated, False if item missing.
    """
    if key in _DB:
        _DB[key].update(patch)
        return True
    return False

def delete_item(key: str) -> bool:
    """
    Delete item at key. Return True if deleted, False if item missing.
    """
    if key in _DB:
        del _DB[key]
        return True
    return False

def clear_db() -> None:
    """Helper for tests (remove all items)."""
    global _DB
    _DB = {}
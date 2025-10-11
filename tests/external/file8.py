"""
file8.py
Contains: functools, lru_cache, partial, cached_property, retry decorator
"""
from __future__ import annotations
from functools import lru_cache, partial, wraps
from typing import Callable

# lru_cache example
@lru_cache(maxsize=128)
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

# simple retry decorator
def retry(times: int = 3):
    def deco(fn: Callable):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            last_exc = None
            for i in range(times):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    print(f"Attempt {i+1} failed: {e}")
            raise last_exc
        return wrapper
    return deco

@retry(times=2)
def flaky(x: int) -> int:
    if x % 2 == 0:
        raise ValueError('bad')
    return x

# partial usage
def multiply(a: int, b: int) -> int:
    return a * b

double = partial(multiply, 2)

class HasCache:
    def __init__(self, value: int):
        self._value = value

    @property
    def value(self) -> int:
        return self._value

    # emulate cached_property for older versions
    @property
    def cached(self) -> int:
        if not hasattr(self, '_cached'):
            self._cached = self._value * 10
        return self._cached

if __name__ == '__main__':
    print('fib(10)=', fib(10))
    try:
        print(flaky(2))
    except Exception as e:
        print('flaky failed as expected')
    print('double(5)=', double(5))
    print(HasCache(3).cached)

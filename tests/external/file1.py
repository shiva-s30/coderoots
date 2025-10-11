"""
file1.py
Contains: assignments, functions, decorators, closures, lambdas, comprehensions, generator, async function
"""
from __future__ import annotations
import asyncio
from functools import wraps
from typing import Callable, Iterable, Iterator, List, Dict

# module-level assignments
PI = 3.14159
_config: Dict[str, object] = {"debug": True, "max_items": 100}

# simple decorator
def debug(fn: Callable) -> Callable:
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if _config.get("debug"):
            print(f"DEBUG: Calling {fn.__name__} args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

# decorator with argument
def multiplier(factor: int):
    def deco(fn: Callable) -> Callable:
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return fn(*args, **kwargs) * factor
        return wrapper
    return deco

@debug
def add(a: int, b: int) -> int:
    return a + b

@multiplier(3)
def ten() -> int:
    return 10

# closure and lambda
def make_adder(x: int) -> Callable[[int], int]:
    def adder(y: int) -> int:
        return x + y
    return adder

add_five = make_adder(5)

# comprehensions and generator
def squares(n: int) -> List[int]:
    return [i * i for i in range(n)]

def lazy_squares(n: int) -> Iterator[int]:
    for i in range(n):
        yield i * i

# generator expression usage
even_squares = (x for x in squares(20) if x % 2 == 0)

# async example (does not start event loop at import)
async def async_work(x: int) -> int:
    await asyncio.sleep(0)
    return x * 2

# high-order function using iterable
def sum_mapped(iterable: Iterable[int], fn: Callable[[int], int]) -> int:
    return sum(fn(i) for i in iterable)

# large function to ensure file >50 lines
def complex_operation(data: List[int]) -> Dict[str, object]:
    # mix several constructs: comprehensions, lambdas, nested functions
    filtered = [x for x in data if x >= 0]

    mapper = lambda v: v * PI

    def stats(values: List[float]) -> Dict[str, float]:
        if not values:
            return {"min": 0.0, "max": 0.0, "avg": 0.0}
        return {"min": min(values), "max": max(values), "avg": sum(values) / len(values)}

    mapped = [mapper(v) for v in filtered]
    s = stats(mapped)

    return {
        "count": len(mapped),
        "stats": s,
        "sample": mapped[:5],
    }

# if someone runs the file
if __name__ == "__main__":
    print(add(2, 3))
    print(ten())
    print(add_five(7))
    print(next(even_squares))
    print(complex_operation(list(range(-5, 20))))

"""
file10.py
Contains: argparse CLI, contextlib, yield from, iterator protocol, nested functions
"""
from __future__ import annotations
import argparse
from contextlib import suppress
from typing import Iterable, Iterator

class SimpleRange:
    def __init__(self, n: int):
        self._n = n

    def __iter__(self) -> Iterator[int]:
        for i in range(self._n):
            yield i

# function with nested functions and closures
def make_multiplier(factor: int):
    def mul(x: int) -> int:
        return x * factor
    return mul

# function that consumes an iterator and returns a list
def collect(it: Iterable[int]) -> list[int]:
    return [x for x in it]

# CLI
def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Sample CLI for file10')
    parser.add_argument('--n', type=int, default=5, help='upper bound')
    parser.add_argument('--factor', type=int, default=2, help='multiplier')
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    rng = SimpleRange(args.n)
    mult = make_multiplier(args.factor)
    values = collect(map(mult, rng))
    with suppress(Exception):
        print('values=', values)

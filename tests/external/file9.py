"""
file9.py
Contains: json, os env, sys argv, iterators, generator send, yield from
"""
from __future__ import annotations
import json
import os
import sys
from typing import Iterator, Generator

def save_json(path: str, data: dict) -> None:
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, indent=2)

# generator that accepts sent values
def running_total() -> Generator[int, int, None]:
    total = 0
    try:
        while True:
            x = yield total
            if x is None:
                break
            total += x
    except GeneratorExit:
        print('Generator closed')

# combine generators
def chain_generators(*gens: Iterator[int]) -> Iterator[int]:
    for g in gens:
        yield from g

if __name__ == '__main__':
    # environment info
    print('HOME=', os.environ.get('HOME'))
    print('argv=', sys.argv)

    # demo generator send
    gen = running_total()
    print(next(gen))  # start -> yields 0
    print(gen.send(5))
    print(gen.send(10))
    gen.close()

    # save sample
    save_json('tests/generated/sample_out.json', {'ok': True})

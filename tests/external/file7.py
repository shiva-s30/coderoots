"""
file7.py
Contains: Enum, mixins, multiple inheritance, MRO demonstration
"""
from __future__ import annotations
from enum import Enum, auto
from typing import Any

class Color(Enum):
    RED = auto()
    GREEN = auto()
    BLUE = auto()

class ReprMixin:
    def __repr__(self) -> str:
        attrs = ', '.join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{self.__class__.__name__}({attrs})"

class JsonMixin:
    def to_json(self) -> dict:
        return {k: v for k, v in self.__dict__.items()}

class Vehicle(ReprMixin):
    def __init__(self, make: str, year: int):
        self.make = make
        self.year = year

class Flying:
    def fly(self) -> str:
        return "flying"

class Car(Vehicle, JsonMixin):
    def drive(self) -> str:
        return "driving"

class FlyingCar(Car, Flying):
    def travel(self) -> str:
        return f"{self.drive()} and {self.fly()}"

# MRO check
def show_mro(cls: type) -> list[type]:
    return list(cls.__mro__)

if __name__ == '__main__':
    fc = FlyingCar('Acme', 2020)
    print(fc)
    print(fc.to_json())
    print(show_mro(FlyingCar))
    print('Colors:', [c.name for c in Color])

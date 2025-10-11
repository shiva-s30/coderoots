"""
file2.py
Contains: classes, inheritance, metaclass, descriptor, slots, properties, operator overloading
"""
from __future__ import annotations
from typing import Any

# simple descriptor
class Typed:
    def __init__(self, name: str, expected_type: type):
        self.name = name
        self.expected_type = expected_type
        self._storage_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self._storage_name, None)

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type) and value is not None:
            raise TypeError(f"Expected {self.expected_type} for {self.name}")
        setattr(instance, self._storage_name, value)

# metaclass that logs creation
class LoggingMeta(type):
    def __new__(mcls, name, bases, namespace):
        cls = super().__new__(mcls, name, bases, namespace)
        cls._created_with_meta = True
        return cls

class Base(metaclass=LoggingMeta):
    id = Typed('id', int)

    def __init__(self, id: int = None):
        self.id = id

    def identify(self) -> str:
        return f"Base(id={self.id})"

# subclass with slots and operator overloading
class Point(Base):
    __slots__ = ("x", "y")

    x = Typed('x', (int, float))
    y = Typed('y', (int, float))

    def __init__(self, x: float, y: float, id: int = None):
        super().__init__(id=id)
        self.x = x
        self.y = y

    def __add__(self, other: 'Point') -> 'Point':
        return Point(self.x + other.x, self.y + other.y)

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y}, id={self.id})"

    @property
    def magnitude(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    @classmethod
    def origin(cls) -> 'Point':
        return cls(0, 0)

    @staticmethod
    def distance(a: 'Point', b: 'Point') -> float:
        return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5

# nested class example
class Container:
    class Item:
        def __init__(self, name: str):
            self.name = name

        def __repr__(self):
            return f"Item({self.name})"

# demonstrate usage if executed
if __name__ == '__main__':
    p1 = Point(1, 2, id=10)
    p2 = Point(3, 4)
    print(p1 + p2)
    print("magnitude:", p1.magnitude)
    print("distance:", Point.distance(p1, p2))
    print(Container.Item("foo"))

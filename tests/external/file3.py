"""
file3.py
Contains: dataclass, NamedTuple, typing generics, Protocol, TypeVar, Generic
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import NamedTuple, TypeVar, Generic, List, Iterable, Protocol, Optional

T = TypeVar('T')

class Serializer(Protocol[T]):
    def serialize(self, obj: T) -> str:
        ...


@dataclass
class Person:
    name: str
    age: int
    tags: List[str] = field(default_factory=list)

    def birthday(self) -> None:
        self.age += 1

class PointNT(NamedTuple):
    x: float
    y: float

class Container(Generic[T]):
    def __init__(self, items: Optional[List[T]] = None):
        self.items: List[T] = items or []

    def add(self, item: T) -> None:
        self.items.append(item)

    def extend(self, other: Iterable[T]) -> None:
        self.items.extend(other)

    def first(self) -> Optional[T]:
        if not self.items:
            return None
        return self.items[0]

# simple serializer implementation
class PersonSerializer:
    def serialize(self, obj: Person) -> str:
        return f"Person(name={obj.name!r}, age={obj.age})"

# function using type variables
def repeat(item: T, n: int) -> List[T]:
    return [item for _ in range(n)]

# ensure file length
def build_people(n: int) -> List[Person]:
    people = [Person(name=f"Person{i}", age=20 + (i % 10)) for i in range(n)]
    for p in people:
        if p.age < 25:
            p.tags.append('young')
    return people

if __name__ == '__main__':
    people = build_people(5)
    c = Container[Person]()
    c.extend(people)
    print(c.first())
    print(PersonSerializer().serialize(people[0]))

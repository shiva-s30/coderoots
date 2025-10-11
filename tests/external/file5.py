"""
file5.py
Contains: threading, locks, events, simple producer/consumer
"""
from __future__ import annotations
import threading
import time
from collections import deque
from typing import Deque, Optional

buffer: Deque[int] = deque()
BUFFER_SIZE = 5

lock = threading.Lock()
not_empty = threading.Condition(lock)
not_full = threading.Condition(lock)

class Producer(threading.Thread):
    def __init__(self, items: int, delay: float = 0.1):
        super().__init__()
        self.items = items
        self.delay = delay

    def run(self) -> None:
        for i in range(self.items):
            with not_full:
                while len(buffer) >= BUFFER_SIZE:
                    not_full.wait()
                buffer.append(i)
                print(f'Produced {i}')
                not_empty.notify()
            time.sleep(self.delay)

class Consumer(threading.Thread):
    def __init__(self, name: str, delay: float = 0.2):
        super().__init__(name=name)
        self.delay = delay
        self.running = True

    def run(self) -> None:
        while self.running:
            with not_empty:
                while not buffer:
                    not_empty.wait(timeout=1)
                    if not buffer:
                        # timed out, stop
                        self.running = False
                        break
                if buffer:
                    item = buffer.popleft()
                    print(f"{self.name} consumed {item}")
                    not_full.notify()
            time.sleep(self.delay)

if __name__ == '__main__':
    p = Producer(items=10)
    c = Consumer(name='C1')
    p.start()
    c.start()
    p.join()
    c.join()
    print('Done')

"""
file4.py
Contains: context managers, contextlib, pathlib, regex, file IO
"""
from __future__ import annotations
import re
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

@contextmanager
def open_readable(path: Path) -> Iterator[str]:
    f = path.open('r', encoding='utf-8')
    try:
        yield f
    finally:
        f.close()

# small utility to read and search
def find_all(pattern: str, path: Path) -> list[re.Match]:
    matches = []
    p = re.compile(pattern)
    with open_readable(path) as fh:
        for line_no, line in enumerate(fh, 1):
            for m in p.finditer(line):
                matches.append((line_no, m.group(0)))
    return matches

# create a sample file function
def create_sample_file(path: Path) -> None:
    content = """
Hello world 123
Contact: user@example.com
Numbers: 100, 200, 300
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')

# combining pathlib with regex
def extract_emails(path: Path) -> list[str]:
    email_re = r"[\w.]+@[\w.]+"
    found = find_all(email_re, path)
    return [m for _, m in found]

if __name__ == '__main__':
    sample = Path(__file__).parent / 'data' / 'sample.txt'
    create_sample_file(sample)
    print('emails:', extract_emails(sample))

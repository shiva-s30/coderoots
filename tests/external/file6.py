"""
file6.py
Contains: subprocess usage, environment variables, os, sys
"""
from __future__ import annotations
import os
import sys
import subprocess
from typing import List

def run_command(cmd: List[str], capture: bool = True) -> int:
    print(f"Running: {cmd}")
    try:
        result = subprocess.run(cmd, check=False, capture_output=capture, text=True)
        if capture:
            print('stdout:', result.stdout.strip())
            print('stderr:', result.stderr.strip())
        return result.returncode
    except FileNotFoundError:
        print('Command not found:', cmd[0])
        return -1

def env_info() -> dict:
    return {
        'cwd': os.getcwd(),
        'python': sys.executable,
        'path': os.environ.get('PATH', ''),
    }

if __name__ == '__main__':
    print(env_info())
    # try a harmless command
    run_command([sys.executable, '--version'])

    # note: don't run heavy or destructive commands here

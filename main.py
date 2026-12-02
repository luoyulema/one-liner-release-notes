#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun one-liner entry. Prints the entry from entry.txt."""
from pathlib import Path

LINE = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
print(LINE)

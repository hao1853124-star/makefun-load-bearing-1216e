#!/usr/bin/env python3
"""Write the entry text to the output directory."""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

line = (HERE / "entry.txt").read_text(encoding="utf-8")
assert 1 <= len(line) <= 200
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "entry.txt").write_text(line, encoding="utf-8")
print(f"OK: {len(line)} chars")

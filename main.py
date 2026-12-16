#!/usr/bin/env python3
"""Validator for the load-bearing excuse.

The empty catch block is the joke and the argument at once: it swallows
the error the payment provider sends on every successful charge, so
removing the workaround would decline every card. This program keeps
the excuse to one line under the 200-character gate, insists both the
catch block and the declined cards survive editing, and bans vague
phrases that would let the excuse dodge explaining why it cannot move."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 200
REQUIRED = ('empty catch block', 'load-bearing', 'payment provider', 'successful charge', 'decline every card')
STOCK = ('temporary fix', 'for now', 'technical debt', 'legacy reasons', 'do not touch')


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in line:
            problems.append(f"required beat missing: {phrase}")
    for stock in STOCK:
        if stock in line.lower():
            problems.append(f"stock phrasing banned: {stock}")
    if line.count("so ") != 1:
        problems.append("one consequence clause; cause, then cost")
    return problems


def main() -> int:
    line = ENTRY.read_text(encoding="utf-8")
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, catch block holding the building up -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

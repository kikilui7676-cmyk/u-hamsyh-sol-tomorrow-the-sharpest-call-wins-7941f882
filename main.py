#!/usr/bin/env python3
"""SOL Tomorrow — entry writer (stdlib only).

Writes the single sharpest SOL price call to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: same bytes on every run, no trailing newline, no clock.
Gate enforced here too: 1-300 characters, so a bad line fails loudly
instead of shipping an invalid entry.
"""

import os
import sys


SOL_CALL = (
    "SOL closes above $70 Dec 5, from $66.50: SOL +2.1% vs BTC -4.7%, "
    "$62.61 low held on $8B capitulation volume, BTC basing at $50k. "
    "Wrong if SOL's daily close is below $63.20."
)

MAX_CHARS = 300


def _entry_text() -> str:
    """The call, exactly as submitted (no trailing newline)."""
    text = SOL_CALL
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    return text


def _check(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(line)} outside 1-{MAX_CHARS}")
    if not line.strip():
        raise SystemExit("entry is empty")
    if "$" not in line or "Wrong if" not in line:
        raise SystemExit("entry is missing its level or its invalidation")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    line = _entry_text()
    _check(line)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — one short call.

Writes a single sharp SOL price call for 5 Dec 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-300 chars).

The call was picked by a 22-candidate pairwise tournament: concrete
level + real market driver + checkable invalidation beats vague
confidence. Live data behind it (CoinGecko, 2026-12-04 ~10:00 UTC):
SOL $66.50 (+2.13% 24h, 24h low $62.61, 24h high $70.68, 7d -9.55%,
24h volume $7.96B) vs BTC $50,401 (-4.65% 24h) — SOL outperforming
BTC by ~7 points on capitulation volume while BTC sits at $50k.

Stdlib only. No network, no input files: the entry is a fixed string.
"""

import os
import sys

ENTRY = (
    "SOL closes above $70 Dec 5, from $66.50: "
    "SOL +2.1% vs BTC -4.7%, $62.61 low held on $8B "
    "capitulation volume, BTC basing at $50k. "
    "Wrong if SOL's daily close is below $63.20."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 300:
        print(f"entry is {len(ENTRY)} chars, must be 1-300", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

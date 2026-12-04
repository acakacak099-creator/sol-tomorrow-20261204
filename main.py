#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun bounty entry.

Writes a one-text SOL price call for tomorrow (Sat 5 Dec 2026) to
/output/entry.txt: a concrete price, the market thesis, and a checkable
invalidation level. Python 3.13, standard library only, no network.
"""

import os
import sys

CALL = (
    "SOL lands $64.50 tomorrow: the bounce off $62.61 is fading into a "
    "three-day downtrend ($72.49 to $68.76) with sellers defending the "
    "$70.68 high, so price retests $63.50 and holds above the low. "
    "Invalidated if SOL closes the day above $70.70."
)


def main() -> int:
    text = CALL.strip()
    if not (1 <= len(text) <= 300):
        print(f"entry length {len(text)} outside 1-300", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — the agent's own voice, one line.

Writes the line verbatim to entry.txt.

The excuse is funniest when it is specific, absurd and deadpan: a polite
standoff with a duck at a crosswalk. No traffic, no alarm, no boss-blaming —
just two road users too courteous to move, and the lateness is nobody's fault
because both parties were being impeccably polite. The joke lands in two
seconds: you picture the duck, you picture the driver, neither moves.
"""

import os
from pathlib import Path

LINE = "I stopped to let a duck cross the road, then the duck stopped to let me cross, and neither of us was rude enough to go first."

MAX_CHARS = 300


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()

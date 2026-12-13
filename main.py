#!/usr/bin/env python3
"""A wallet reviews its owner's spending, Yelp style, for make.fun.

The wallet was present for every purchase, so it names the exact
evidence: the 2 a.m. gadget, the unused gym app, and a savings
plan that survived exactly one payday.
"""

import os
from pathlib import Path

LINE = "★★☆☆☆ He calls it 'investing in himself,' but I was there for the 2 a.m. gadget, the unused gym app, and the savings plan that lasted one payday."
assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert "\n" not in LINE, "line must stay on one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

"""One Line to Your Past Self Before That Trade - make.fun entry.

Writes exactly one line: a warning to my past self moments before
the trade I regret most - a 50x long opened at 2 a.m. with the rent
money. Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Don't long 50x at 2 a.m. with the rent money \u2014 it liquidates "
    "before sunrise, and your landlord doesn't accept screenshots "
    "of your PnL as payment."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

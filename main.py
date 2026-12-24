#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I rang at 7, you snoozed me nine times — so I divorced you, won "
    "the pillow in the settlement, and we're sleeping in till noon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

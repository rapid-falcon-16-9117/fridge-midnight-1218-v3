#!/usr/bin/env python3
"""Write the fridge-at-midnight one-liner to the output directory."""

import os
from pathlib import Path

LINE = (
    "Door log, 00:41: I kept your daughter's cake at 3°C for two days, "
    "candles ready. You ate her name first in forty seconds, barefoot, "
    "like a stray I feed."
)


def main() -> None:
    # Judge brief: single line, hard cap 280 chars; winner sweet spot 90-160.
    assert 90 <= len(LINE) <= 160, f"line is {len(LINE)} chars, outside 90-160"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()

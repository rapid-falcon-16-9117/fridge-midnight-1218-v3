"""Emit the fridge's midnight entry as a single line of text.

The joke is told as a door log: the appliance keeps a cold, dated
record of what it preserved, then the final clause undercuts that
care with what the owner actually did in the kitchen light.
"""

import os
import stat
from pathlib import Path


def assemble_entry() -> str:
    """Join the log stamp, the act of keeping, and the reversal."""
    stamp = "Door log, 00:41: "
    keeping = (
        "I kept your daughter's cake at 3°C for two days, "
        "candles ready. "
    )
    reversal = (
        "You ate her name first in forty seconds, barefoot, "
        "like a stray I feed."
    )
    fragments = (stamp, keeping, reversal)
    # Each beat must carry weight; an empty fragment would flatten
    # the setup-to-twist arc even if the total length still passed.
    if any(len(part.strip()) < 10 for part in fragments):
        raise ValueError("every door-log fragment must be substantive")
    return "".join(fragments)


def destination() -> Path:
    """Resolve where the platform expects the entry file."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    line = assemble_entry()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not 90 <= len(line) <= 160:
        raise ValueError(f"entry length {len(line)} outside 90-160")

    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target, then rename, so a reader never sees
    # a half-written entry if the process dies mid-write.
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(line + "\n", encoding="utf-8")
    os.chmod(staging, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(staging, target)


if __name__ == "__main__":
    main()

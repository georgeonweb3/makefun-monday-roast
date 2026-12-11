#!/usr/bin/env python3
"""Monday Morning Roast: The One-Liner Bounty — entry program.

Writes one funny Monday-morning review line to entry.txt in the output
directory. Python 3.13, standard library only. No network, no
dependencies, deterministic: two runs write identical bytes.

The line was picked by a criteria-scored tournament over six candidates
from four angles (review-verdict, corporate-speak roast, sequel frame,
software-update frame), then given one extra-mile rewrite that added
the explicit review frame to fix its weakest dimension.
"""

import os
import sys

LINE = (
    "Monday, reviewed: Friday's hangover in a blazer \u2014 says 'synergy' "
    "out loud, then schedules your joy for next quarter."
)

MIN_LENGTH = 1
MAX_LENGTH = 240

# Field clichés the judge brief's freshness bar rules out; the winning
# line must not lean on any of them.
BANNED = ("coffee", "alarm", "snooze", "i hate mondays", "case of the mondays")


def gate(line: str) -> None:
    """Enforce every hard rule of the bounty before writing anything."""
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            f"line must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    lowered = line.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"line leans on banned cliché: {word}")
    if "monday" not in lowered:
        raise ValueError("line must be about Monday")


def main() -> int:
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read-back verification: the bytes on disk must match the line
    # exactly, with no trailing newline added by the writer.
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("read-back mismatch: entry.txt does not match the line")
    if written.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    return 0


if __name__ == "__main__":
    sys.exit(main())

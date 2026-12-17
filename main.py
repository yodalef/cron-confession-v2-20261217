"""Emit one scheduling confession for the make.fun judges."""

import os
from pathlib import Path

# The seating plan, not the scheduler, takes the fall here.
CONFESSION = (
    "I blame five cron fields for never introducing themselves: "
    "I seated the month in the minute's chair, so 'once' kept arriving 1,440 times."
)
CEILING = 140


def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CEILING:
        raise ValueError(f"confession length {len(CONFESSION)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(len(CONFESSION))


if __name__ == "__main__":
    deliver()

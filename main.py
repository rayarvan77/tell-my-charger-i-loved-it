#!/usr/bin/env python3
"""One Percent, One Last Line — a smartphone's final words at 1% battery.

The joke lands in three beats: farewell to the charger, surrender to
sleep, then the petty final complaint about screen-poking. 81 chars.
"""

from pathlib import Path

LAST_LINE = "Tell my charger I loved it; I'm going to sleep now, please stop poking my screen."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LAST_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

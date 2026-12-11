# SPDX-License-Identifier: MIT
"""Print the single late-excuse sentence for the judge."""

from pathlib import Path

EXCUSE = "Sorry I'm late — I wandered into the wrong wedding and got cast as the late groom"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

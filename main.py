#!/usr/bin/env python3
"""Half-asleep bargaining, saved to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Nine more minutes — tonight-me swears he'll be in bed by nine, "
    "and frankly that's his problem now."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    assert out.read_text(encoding="utf-8") == LINE
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()

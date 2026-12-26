#!/usr/bin/env python3
"""Writes my one line for the alarm clock bounty to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Just nine more minutes and I'll be in bed by nine tonight. "
    "We both know that's a lie. Say yes anyway."
)


def main():
    assert "\n" not in LINE, "entry has to stay one line"
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

    # read it back so a bad write fails here instead of at judging time
    written = out.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "what landed in the file is not the line"
    print(f"wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()

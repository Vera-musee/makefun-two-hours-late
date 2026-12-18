#!/usr/bin/env python3
# Two hours late, one alarm with negotiating skills.
import os
import sys
from pathlib import Path

EXCUSE = "Sorry, my alarm negotiated a two-hour extension without asking me, but I am awake, dressed, and already sprinting your way."
LIMIT = 160


def check_excuse(text):
    # An excuse should be present, concise, single, punctuated.
    if len(text.strip()) == 0:
        raise ValueError("excuse is blank")
    if len(text) > LIMIT:
        raise ValueError("excuse is too long")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be one line")
    if not text.endswith("."):
        raise ValueError("excuse must end with a period")


def landing_spot():
    # OUTPUT_DIR first, MAKEFUN_OUTPUT_DIR second, /output last.
    return Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    check_excuse(EXCUSE)
    spot = landing_spot()
    spot.mkdir(parents=True, exist_ok=True)
    (spot / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

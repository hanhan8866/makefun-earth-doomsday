#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

The program writes the one-line prediction to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

ENTRY = "April 2. The universe sent the doomsday warning a day early, and everyone said \"nice try.\""

OUT_PATH = "/output/entry.txt"


def line_in_gate(text):
    """Gate: 1-200 chars, not only whitespace. Anything else is refused."""
    size = len(text)
    ok = 1 <= size <= 200 and text.strip() != ""
    if not ok:
        raise SystemExit("doomsday line is %d chars (blank=%s); the gate wants 1-200" % (size, text.strip() == ""))


def main():
    line_in_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

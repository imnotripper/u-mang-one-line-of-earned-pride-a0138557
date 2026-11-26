#!/usr/bin/env python3
"""One line of earned pride for u-mang-one-line-of-earned-pride-a0138557.

Writes the chosen line - a quiet, earned moment of pride for someone in a
scene - to /output/entry.txt with no trailing newline, so the file is exactly
the line, well within the 240-character gate.
"""

import os

LINE = "He taught himself to read at sixty-two, and tonight he read his granddaughter's birthday card aloud, slowly, without stopping once."

def main():
    # Enforce the bounty gate in the program itself: 1-240 chars, not blank.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, gate is 1-240"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

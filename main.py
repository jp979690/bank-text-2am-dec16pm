#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Writes the entry line to /output/entry.txt."""
import os

LINE = "It's me, your balance: that 2 A.M. air fryer has a name now, and apparently so does the overdraft."

def main():
    # Gate: 1-179 characters, one line, in the account's voice.
    assert 1 <= len(LINE) <= 179 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

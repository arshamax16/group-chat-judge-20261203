#!/usr/bin/env python3
"""Name the group chat between me and the judge AI.

Writes one funny group chat name to /output/entry.txt.
"""
import os

NAME = "Me, the Judge & My Last Two Brain Cells"


def main():
    # The gate allows 1-140 characters; fail loudly instead of shipping
    # an entry the scorer would refuse.
    text = NAME.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

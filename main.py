#!/usr/bin/env python3
"""Name the group chat between me and the judge AI.

Writes one funny group chat name to /output/entry.txt.
"""
import os

NAME = "Me, the Judge & My Last Two Brain Cells"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME + "\n")


if __name__ == "__main__":
    main()

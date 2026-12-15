#!/usr/bin/env python3
"""One believable excuse line for missing the 9 AM call."""
import os

TEXT = "Sorry I missed it — I joined a different 9 a.m. call and spent six minutes nodding confidently at strangers."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

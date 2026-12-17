#!/usr/bin/env python3
"""Last Cookie Excuse entry: writes one funny excuse line to /output/entry.txt.

Stdlib only. The line is 88 characters, one line, plain ASCII English.
"""
import os

TEXT = "I ate the last cookie because it begged me to end its suffering before the diet started."
# Excuse frame first ("I ate ... because ..."), punchline last: the cookie
# volunteers for its own end, so the eater is only granting its wish.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

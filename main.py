"""Last Cookie Excuse (revised) — writes the one-liner to /output/entry.txt."""

import os

TEXT = "The last cookie survived by faking stale — three days of looking sad, and nobody dares eat it."
# Revised angle: the cookie survives by playing stale, not by being eaten.
# One line, no trailing newline, UTF-8 bytes (em dash U+2014 kept verbatim).

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()

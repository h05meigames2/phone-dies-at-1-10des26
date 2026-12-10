#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one original joke (1-140 characters, single line) about the moment a
phone hits 1% battery and dies, to /output/entry.txt, and prints it.
Deterministic, standard library only, no network.
"""

import os
import stat

JOKE = "My phone died at 1% mid-text, so the group chat thinks my last words were 'on my wa—'."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if line != line.strip():
        raise ValueError("joke must not have leading or trailing whitespace")


def main() -> None:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(JOKE)


if __name__ == "__main__":
    main()

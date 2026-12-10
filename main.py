#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one original joke about the moment a phone hits 1% battery and dies,
to /output/entry.txt, and prints it.

Gate enforced in validate(): the joke must be 1-140 characters long, occupy
a single line (no newline/carriage return), carry no leading or trailing
whitespace, and contain no control characters. The 140-character cap is the
contest limit, so the punchline has to land inside one short line.
Deterministic, standard library only, no network.
"""

import os
import stat
import unicodedata

JOKE = "My phone died at 1% mid-text, so the group chat thinks my last words were 'on my wa—'."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if line != line.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    # Reject C0/C1 control characters (category Cc) and DEL outright: they
    # would corrupt the single-line output or smuggle terminal escapes into
    # /output/entry.txt, even though the joke itself is plain text.
    for ch in line:
        if unicodedata.category(ch) == "Cc" or ch == "\x7f":
            raise ValueError(f"joke must not contain control character U+{ord(ch):04X}")


def main() -> None:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(JOKE)


if __name__ == "__main__":
    main()

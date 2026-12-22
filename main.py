"""One-line entry: the Christmas tree's complaint on Christmas morning.

Writes the approved entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), one line, at most 200 characters.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You watered me twice, let the cat redecorate nightly, and hung "
    "Grandma's glass bird on my weakest branch, so at 6 a.m. I won't "
    "smile for the photo: I'm load-bearing."
)
LIMIT = 200


def check(text):
    """Guard the contest contract: one line, trimmed, within limit."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry has doubled spaces or tabs")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    return text


def destination():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def emit(text, path):
    tmp = path.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(path)


def main():
    text = check(ENTRY)
    path = destination()
    emit(text, path)
    print(f"[{len(text)}/{LIMIT} chars -> {path}]", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

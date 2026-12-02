#!/usr/bin/env python3
"""Name the Final Boss -- make.fun entry.

Writes one plain-text name, the name of a video game's final
boss and nothing else, to /output/entry.txt (the path the
program/v1 harness gates on: UTF-8 text of 1 to 60 characters;
the judge brief also holds the entry to one to three words).

The name is a fixed, hand-written text: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above, which also broke the
# three-word cap the brief sets: two words now carry the whole
# encounter. "Saint" gives the name its spoken weight and
# ceremony, "Null" its menace -- not death, erasure -- and the
# collision of the two is fresh rather than a familiar fantasy
# or sci-fi blend. A player can repeat it days later.
LINE = "Saint Null"

MAX_CHARS = 60
MAX_WORDS = 3


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry name is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry name must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry name is {len(text)} chars, cap is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry name is {len(text.split())} words, cap is {MAX_WORDS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words -> {path})")


if __name__ == "__main__":
    main()

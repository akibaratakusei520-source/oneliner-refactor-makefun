#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the funniest one-line commit message an AI agent could post after
its "small refactor" quietly touched 214 files, to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""
import os

COMMIT = (
    "tiny cleanup: renamed one variable, touched 214 files, changed "
    "nothing (probably) -- if prod breaks, it was already broken"
)
# Deadpan understatement: the smaller the refactor sounds, the bigger
# the diff. The parenthetical is the whole confession.


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = COMMIT.strip()
    assert 1 <= len(text) <= 140, f"commit message is {len(text)} chars"
    assert "\n" not in text, "must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

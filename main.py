#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes one funny new name for a planet of our solar system, plus the
why, in a single line under 200 characters, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line renames Earth "The Unpaid Intern": it is the only planet
running life support for an entire biosphere, and yet everyone
still calls it dirt. The joke comes from the idea (unpaid labour),
the why leans on Earth's own trait (the only life-supporting
planet), and the wording stays tight.
"""

import os

ENTRY = (
    "Earth, renamed 'The Unpaid Intern,' because it does all the "
    "life support around here and still gets called dirt."
)


def main() -> None:
    # Gate check, same as the sealed scorer: 1-200 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

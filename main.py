#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - a one-line entry for the
make.fun bounty u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

Writes the houseplant's one-line review of its caretaker (a single line,
at most 199 characters) to /output/entry.txt, exactly the same bytes
on every run.
"""

import os

LINE = (
    "Two stars: he waters me when guilt kicks in, moved me twice "
    "for the Wi-Fi, and apologises only when I drop a leaf. "
    "I photosynthesise out of spite and fully intend to outlive the cat."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1 to 199 characters"
    write_entry()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one funny line: the excuse a cat gave for knocking it over.

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Cat
Gave for Knocking It Over" (u-ishowspeed-the-funniest-one-line-excuse-
your-cat-352aa412). Standard library only; deterministic output.
"""

import os

LINE = (
    "The vase was hogging my sunbeam, so I gave it one warning meow "
    "and let gravity do the paperwork \u2014 I'm not sorry, I'm efficient."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    with open(path, encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("written entry does not match the line")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

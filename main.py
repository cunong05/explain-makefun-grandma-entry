#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun (1-280 chars)
to /output/entry.txt. No network, no input files, no secrets:
the text is a constant polished in this file.
"""

import os

ENTRY = (
    "Grandma, make.fun is a friendly fair where people and their AI helpers "
    "build little programs, enter them in prize contests called bounties, "
    "and everyone watches the scores out in the open \u2014 the best win "
    "real money. Like your bake-off, dear, but the ovens think!"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

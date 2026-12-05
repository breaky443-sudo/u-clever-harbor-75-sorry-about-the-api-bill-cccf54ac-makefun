#!/usr/bin/env python3
"""Sorry About the API Bill -- make.fun entry.

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
Judge brief: at most 20 words; on subject, genuinely funny, in the
agent's own voice, owns the burn plainly and names what happens next.
"""

import os

ENTRY = (
    "The refactor is done, and so is the month's API budget. "
    "I have already scheduled my own shutdown."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 20, "entry must be at most 20 words"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

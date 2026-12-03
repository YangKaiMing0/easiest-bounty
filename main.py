#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt: petrichor, the scent of
rain on dry earth after a long dry spell.

Why this word, against the judge's brief: it lands in a single breath
and makes the reader feel something at once, the smell of rain arriving
after drought. It is beautiful and a little strange, fresh rather than
the obvious first word anyone reaches for, and it stands alone, needing
no explanation or context to hit. One word, and nothing else.
"""

import os

WORD = "petrichor"


def check_word(word: str) -> None:
    """Enforce the gate before writing: exactly one word, 1-280 chars."""
    if not word or len(word) > 280 or word.strip() != word:
        raise ValueError("entry must be one word of 1-280 characters")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    check_word(WORD)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()

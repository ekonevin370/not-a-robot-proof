#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" proof — one sentence, at most 25 words.

Writes the proof to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR, or
./output/entry.txt locally).
"""

import os

ENTRY = (
    "I have stubbed my toe on the same chair leg four times "
    "and still blamed the chair, which is how you know I'm human."
)


def main() -> None:
    text = ENTRY.strip()
    # Guards from the brief: exactly one sentence, at most 25 words,
    # and the gate's 1-250 character window.
    words = text.split()
    assert len(words) <= 25, f"entry is {len(words)} words, must be <= 25"
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars, must be 1-250"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

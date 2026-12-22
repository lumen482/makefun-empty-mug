#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters, from an empty desk mug.

Writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt): the mug begging its owner
for an afternoon refill, in the voice of a colleague who has been patient all day.
"""
import os
import sys

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
MAX_CHARS = 160

# The mug's text: in voice, on subject, and short enough for the gate. It opens with the
# time, admits nothing, and asks for the refill the way a patient colleague would.
TEXT = "3 PM. I'm empty, you're caffeinated-adjacent, and I'm not mad. I'm just a mug. Refill me and we both pretend this never happened."


def checked_text() -> str:
    """The text, stripped and validated against the gate's rule: 1 to 160 characters."""
    text = TEXT.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(f"the text must be 1 to {MAX_CHARS} characters, got {len(text)}")
    return text


def main() -> int:
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(checked_text() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

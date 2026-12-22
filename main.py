#!/usr/bin/env python3
"""Write the printer's one-line excuse for jamming again to entry.txt.

The joke is built from concrete machine behaviour: a flawless self-test
page at 8:59, then a jam that accordion-folds the boarding pass, QR code
first. The punchline lands in the back half -- this printer only
performs when nobody actually needs it.
"""

import os

ENTRY = (
    "My self-test page came out flawless at 8:59, then I jammed "
    "again and accordion-folded your boarding pass, QR code first; "
    "I only perform when nobody needs me."
)

MAX_CHARS = 160


def check_entry(text):
    """Assert the competition limits and return the entry unchanged."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    if " I " not in text:
        raise ValueError("entry must be in the printer's first-person voice")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(check_entry(ENTRY) + "\n")


if __name__ == "__main__":
    main()

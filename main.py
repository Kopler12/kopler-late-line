#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line: the funniest excuse for being late to work.
The entry is written to /output/entry.txt (created if needed).
"""

import os

# The entry line is assembled from beats so each phrase can be
# tweaked independently; the joined result is the submitted line.
BEATS = (
    "My alarm clock quit this morning",
    " \u2014 ",
    "it left a resignation note on my nightstand,",
    " and I was too polite to argue with it.",
)


def build_line() -> str:
    """Join the beats into the single entry line."""
    return "".join(BEATS)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")


def main() -> None:
    entry = build_line()
    validate(entry)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

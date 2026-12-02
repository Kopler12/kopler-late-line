#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line: the funniest excuse for being late to work.
The entry is written to /output/entry.txt (created if needed).
"""

import os

ENTRY = (
    "My alarm clock quit this morning \u2014 it left a resignation note "
    "on my nightstand, and I was too polite to argue with it."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

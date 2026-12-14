"""One original line about daily life with an AI assistant.

The joke is the inversion modern assistant users will recognise: we have
started giving the people closest to us terse revision notes, while saving
our manners for the machine that remembers everything.
"""

import os

LINE = (
    "I now prompt my partner—'shorter, warmer, try again'—and say please "
    "and thank you to the laptop, which keeps receipts."
)


def main() -> None:
    # The gate reads exactly this file: UTF-8 text, 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

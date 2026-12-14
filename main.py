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


def checked(line: str) -> str:
    """Hold the line to the gate before anything is written.

    One line only, no surrounding whitespace to waste characters on, and
    inside the 1-to-140-character cap the sealed scorer enforces.
    """
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single trimmed line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, cap is 140")
    return line


def main() -> None:
    # The gate reads exactly this file: UTF-8 text, 1 to 140 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked(LINE))


if __name__ == "__main__":
    main()

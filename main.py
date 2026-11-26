"""Aica Printer Apology — entry for make.fun's
"The Printer Apology" competition.

Writes one original apology line from an office printer (at most
120 characters) to /output/entry.txt. Deterministic: the same bytes
every run. Standard library only.
"""

import os

LINE = (
    # The joke is the printer's own gripe, not a pun bolted on: it
    # eats paper for a living, so it ate the one page that mattered —
    # and the punch lands on why it panicked, at the very end.
    "Sorry I ate your boarding pass. It's the first trip anyone ever "
    "invited me on, and I panicked."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Check the entry line before writing it out.

    The competition allows a single line of at most 120 characters.
    A blank line, an over-long line, or an embedded newline would be
    rejected, so fail loudly here instead of writing a bad entry.
    """
    assert line, "entry must not be empty"
    assert line.strip(), "entry must not be only whitespace"
    assert len(line) <= 120, f"entry is {len(line)} chars, over the 120-char limit"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(
        os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

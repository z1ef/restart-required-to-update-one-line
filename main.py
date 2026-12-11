#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single popup line — the brutally honest "Restart Required to
Install Updates" notification that arrives right when you have 40
unsaved tabs open — to /output/entry.txt. Deterministic: the line is
a literal in this file, no network, no randomness, no reads from
outside the repository.

The line is a specific confession, not a generic update joke: it names
the exact things at stake in those 40 tabs (the half-written
resignation letter, the one Stack Overflow answer that finally fixed
the bug) and the exact human cost — they will all be gone in 5 minutes.
"""

import os

ENTRY = (
    "Restart Required: your 40 unsaved tabs \u2014 the half-written "
    "resignation letter and the one Stack Overflow answer that finally "
    "fixed the bug \u2014 will be gone in 5 minutes."
)


def main() -> None:
    text = ENTRY
    # Built-in self-checks (gate: UTF-8 text, 1-199 chars, not only
    # whitespace, single line, no trailing newline).
    assert isinstance(text, str)
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

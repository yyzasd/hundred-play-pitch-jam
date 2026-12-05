#!/usr/bin/env python3
"""Lift Operator — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt and validates it against the
competition rules: exactly four lines (Name / Hook / Core loop / Why replay),
each line opening with its label, at most 120 words and at most 800
characters, plain UTF-8 text, no trailing newline.
"""

import os
import sys

PITCH = """Name: Lift Operator
Hook: You run the last hand-cranked elevator in a 40-storey building, and half your passengers are lying about the floor they want.
Core loop: The doors open, a passenger names a floor — you check their keycard, their shoes, their sweat — then crank the lever and drop them where they actually belong before the next bell rings.
Why replay: Every shift deals 12 new passengers from a roster of 60 liars, plus one building event — a fire drill, a blackout, a wedding — that rewrites the rules, and a perfect shift unlocks a new floor of regulars to learn."""

MAX_WORDS = 120
MAX_CHARS = 800

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(text):
    lines = text.split("\n")
    assert len(lines) == 4, f"expected exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be empty"
    for line, label in zip(lines, LABELS):
        assert line.startswith(label), (
            f"line must start with {label!r}, got {line[:40]!r}"
        )
        assert line[len(label):].strip(), f"line {label!r} must have content"
    assert not text.endswith("\n"), "entry must not end with a trailing newline"
    words = len(text.split())
    assert words <= MAX_WORDS, f"{words} words exceeds {MAX_WORDS}"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    return words


def main():
    words = validate(PITCH)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: 4 lines, {words} words, {len(PITCH)} chars")


if __name__ == "__main__":
    main()

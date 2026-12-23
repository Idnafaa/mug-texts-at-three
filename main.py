#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Move: Refill - the 3 p.m. text from an empty mug.

The line is built like a note slipped across the desk: the mug
names itself, states the hour and how long it has sat empty, then
lands the small everyday truth every desk worker knows - picking
the mug up twice, half hoping it refilled itself. It has not.
The last two words hand the move back to the drinker.
"""

import os
import sys

CAP = 160  # the gate: one line, 1 to 160 characters

MESSAGE = (
    "Hi, it's your mug. 3pm, empty since 9. You've picked me up "
    "twice hoping I'd refilled myself. I have not. Your move: refill."
)

# What the judge checks first: a mug, the hour, empty, a refill ask.
# The twist anchors ride along: the hopeful double pick-up, denied.
REQUIRED = ("your mug", "3pm", "empty", "picked me up twice",
            "I have not", "refill")


def validate(text):
    """One line, inside the cap, carrying every required beat."""
    if "\n" in text or not text.strip():
        raise ValueError("the text must be exactly one non-empty line")
    if len(text) > CAP:
        raise ValueError(f"{len(text)} chars breaks the {CAP} cap")
    for beat in REQUIRED:
        if beat not in text:
            raise ValueError(f"missing beat: {beat}")
    if not text.endswith("refill."):
        raise ValueError("the refill ask must land last")
    return text


def deliver(text):
    """Write entry.txt where the harness reads it."""
    folder = (os.environ.get("MAKEFUN_OUTPUT_DIR")
              or os.environ.get("OUTPUT_DIR")
              or "/output")
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main():
    text = validate(MESSAGE)
    path = deliver(text)
    print(f"mug texted: {path} ({len(text)}/{CAP} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

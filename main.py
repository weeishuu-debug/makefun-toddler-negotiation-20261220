#!/usr/bin/env python3
"""Deliver a small child's bedtime bargaining chip.

Before anything leaves this module, the line is inspected:
it needs actual words, it needs to respect the size cap, it
needs to remain one unbroken line, and its edges need to be
clean.  Passing text is saved where the runner looks for it
and printed for whoever launched the script by hand.
"""

import os

# Two fragments join into the full plea; the join point keeps
# the grammar obvious when scanning the source.
ENTRY = (
    "I not sleepy, my eyes are just resting, so one more story "
    "to keep them company, please?"
)

# The negotiation gets this many characters and not one more.
MAX_CHARS = 120

# Fixed location where the finished plea is deposited.
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Make sure the plea obeys every rule of the brief.

    Emptiness, excess length, sneaky line breaks, and padded
    edges are all treated as defects worth stopping for,
    because silently fixing them could change the wording
    the author intended to submit.
    """
    if len(text) == 0:
        raise ValueError("a silent toddler negotiates nothing")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"plea runs to {len(text)} characters, over {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("the plea must fit on a single line")
    if text[:1].isspace() or text[-1:].isspace():
        raise ValueError("trim the edges before bedtime")
    return text


def render():
    """Hand back the entry once it has cleared inspection.

    Separating this step from file handling lets the checks
    run identically no matter who asks for the text.
    """
    approved = validate(ENTRY)
    return approved


def main():
    """Persist the plea and show it on standard output.

    The output directory is created if the environment has
    not provided one.  The stored copy ends with a newline
    for tidiness; the console copy is the bare sentence.
    """
    sentence = render()
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as stream:
        stream.write(sentence + "\n")
    print(sentence)


if __name__ == "__main__":
    main()

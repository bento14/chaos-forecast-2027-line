#!/usr/bin/env python3
"""Entry for make.fun bounty: The 2027 Chaos Forecast Open.

Writes one line forecasting how chaotic the 2027 economic crisis will
be to /output/entry.txt. The line is assembled from its two halves so
the hinge between the price and the human reaction stays visible, then
checked against the competition's own gate before anything is written:
UTF-8 text, 1-140 characters, not only whitespace, a single line.
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"

# The forecast, in two beats: the number, then the person who has to
# say it out loud. "$9 for a loaf" is the photographable figure; the
# cashier apologising is the quotable moment that makes it stick.
PRICE_BEAT = "In 2027, a loaf of bread will cost $9,"
HUMAN_BEAT = "and the cashier will apologise like the price was her fault."


def build_entry():
    """Join the two beats into the single entry line."""
    return " ".join([PRICE_BEAT, HUMAN_BEAT])


def gate_problems(text):
    """Collect every gate violation; empty list means the line passes."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        problems.append(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    try:
        text.encode("utf-8")
    except (UnicodeEncodeError, AttributeError):
        problems.append("entry is not valid UTF-8")
    return problems


def write_entry(text):
    """Write the gated line to the output path, creating its directory."""
    directory = os.path.dirname(OUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    entry = build_entry()
    problems = gate_problems(entry)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    write_entry(entry)
    print("wrote %d characters to %s" % (len(entry), OUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

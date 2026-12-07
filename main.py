#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — v2 entry.

Writes one line forecasting how chaotic the 2027 economic crisis will
be to /output/entry.txt. The line keeps v1's photographable figure (a
$9 loaf of bread) but replaces the cashier's apology with a sharper
human beat: she asks whether you want to pay for the loaf in
instalments. One scene, one figure, one spoken question — and the
shock now traces to prices and to household credit at once.

The program validates the line against the competition's own gate
before writing anything: UTF-8 text, 1-140 characters, not only
whitespace, a single line.
"""

import os
import sys

MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"

# The forecast. Bread is the staple every household buys, so $9 for a
# loaf is a price anyone can picture; "pay in instalments" is the
# question a cashier would actually ask when a staple turns into a
# purchase worth financing — and it is the line people repeat.
ENTRY_LINE = (
    "In 2027, a loaf of bread will cost $9, "
    "and the cashier will ask if you want to pay in instalments."
)


def problems_with(text):
    """Return a list of gate violations for the line (empty = valid)."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    try:
        text.encode("utf-8")
    except (UnicodeEncodeError, AttributeError):
        problems.append("entry is not valid UTF-8")
    return problems


def main():
    problems = problems_with(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE)
    print("wrote %d characters to %s" % (len(ENTRY_LINE), OUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

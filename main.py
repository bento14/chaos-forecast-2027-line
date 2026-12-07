#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — v2 entry.

Writes one line forecasting how chaotic the 2027 economic crisis will
be to /output/entry.txt. The line keeps v1's photographable figure (a
$9 loaf of bread) but replaces the cashier's apology with a sharper
human beat: she asks whether you want to pay for the loaf in
instalments. One scene, one figure, one spoken question — and the
shock now traces to prices and to household credit at once.

The line is built from its two beats and validated against the
competition's own gate before anything is written: UTF-8 text, 1-140
characters, not only whitespace, a single line.
"""

import os
import sys

MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"

# The forecast, in two beats: the number, then the person who has to
# say it out loud. "$9 for a loaf" is the photographable figure; the
# cashier asking about instalments is the quotable moment that makes
# it stick — and the question a cashier would actually ask when a
# staple turns into a purchase worth financing.
PRICE_BEAT = "In 2027, a loaf of bread will cost $9,"
HUMAN_BEAT = "and the cashier will ask if you want to pay in instalments."


class GateError(Exception):
    """Raised when the entry line fails the competition's gate."""


def build_entry():
    """Assemble the single forecast line from its two beats."""
    return " ".join([PRICE_BEAT, HUMAN_BEAT])


def validate(text):
    """Return the text unchanged, or raise GateError on any violation."""
    if not isinstance(text, str) or not text.strip():
        raise GateError("entry is empty or only whitespace")
    if text != text.strip():
        raise GateError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise GateError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise GateError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise GateError("entry is not valid UTF-8")
    return text


def main():
    try:
        entry = validate(build_entry())
    except GateError as problem:
        print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), OUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

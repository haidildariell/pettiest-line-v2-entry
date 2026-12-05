#!/usr/bin/env python3
"""Petty Line v2 — a one-line complaint about a photo gallery.

The entry is a single fixed sentence, held in one place so the
program can only ever emit exactly that line. Nothing is read
from the network, nothing is random, and nothing depends on
the clock: the same input always produces the same file.

The joke, in one breath: the gallery throws away the single
good selfie as a "near duplicate" and carefully keeps 47
screenshots of a lasagna recipe nobody will ever cook.
"""

import os
import sys

# The entry line. Kept as one literal so there is exactly one
# source of truth for what lands in /output/entry.txt.
ENTRY_LINE = (
    'My gallery deleted my only good selfie as a "near duplicate" '
    "but kept 47 screenshots of a lasagna recipe I will never make."
)

# Competition gate: one line, UTF-8, between 1 and 140 characters.
MIN_CHARS = 1
MAX_CHARS = 140


def pick_output_dir():
    """Return the folder the entry file belongs in.

    The grader provides /output; when it is absent (a local
    run on a laptop) we fall back to an output/ folder next
    to this script, so the run still works end to end.
    """
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def check_line(line):
    """Refuse to write anything that breaks the gate."""
    problems = []
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(
            "length %d is outside %d-%d" % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("line must not contain a newline")
    if line != line.strip():
        problems.append("line must not have leading/trailing space")
    return problems


def write_entry(target, line):
    """Write one line plus its line ending, UTF-8, deterministically."""
    # A trailing newline is the file's line ending, not part of
    # the entry: the stored line itself stays one line, 123 chars.
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    problems = check_line(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1

    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    write_entry(target, ENTRY_LINE)

    print("wrote %s (%d chars)" % (target, len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

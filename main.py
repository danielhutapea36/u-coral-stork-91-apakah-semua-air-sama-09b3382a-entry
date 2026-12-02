#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry.

Writes one witty line (a single line, 1 to 140 characters) to
/output/entry.txt. Deterministic by design: stdlib only, no network,
no randomness, no clock reads. Two runs produce byte-identical
output.

The joke: 60% of your body is water, yet nobody calls you a gallon.
The molecule is the same everywhere — the story is not. The setup
states a true fact (you are mostly water), the punchline turns it
on its head (the same fact would make you a water container, and
nobody treats you as one), so the answer is "no" with a reason that
lands in one breath.
"""

import os

# The line is assembled from its two halves so the joke's structure
# stays visible in the code: the setup states the fact (60% of your
# body is water), the punchline saves the turn for the end (nobody
# calls you a gallon — the formula is the same, the story is not).
# Neither half is funny alone; the turn is the joke.
_CLAUSE_SETUP = "Tidak: 60% tubuhmu adalah air, tapi tak ada yang memanggilmu galon —"
_CLAUSE_PUNCH = "yang sama cuma rumusnya, bukan ceritanya."

MAX_LINE_CHARS = 140  # competition ceiling for the single line


def build_line() -> str:
    """Return the one-line answer.

    The result must be exactly one line: a stray newline in the line
    would silently break the entry format, so fail loudly instead of
    writing a malformed file. It must also be more than whitespace:
    the gate refuses a file that is only white space.
    """
    line = _CLAUSE_SETUP + " " + _CLAUSE_PUNCH
    if "\n" in line or "\r" in line:
        raise ValueError("line clauses must not contain line breaks")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line must contain at least one letter")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    return line


def resolve_output_path() -> str:
    """Return the path of the file the line is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the line to the output file, with no trailing newline.

    The gate requires 1 to 140 characters of UTF-8 text, so the
    line is validated here before it is written: one line, no line
    breaks, and within the limit. After writing, the file is read
    back and its character count re-checked, so a truncated or
    altered write fails loudly instead of shipping a bad entry.
    """
    line = build_line()
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError("line must be 1 to 140 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written line does not match the built line")
    if not 1 <= len(written) <= MAX_LINE_CHARS:
        raise ValueError("written line is outside 1 to 140 characters")


if __name__ == "__main__":
    main()

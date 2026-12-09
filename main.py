#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes one short out-of-office auto-reply line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``), then reads
it back and verifies the file holds exactly the chosen line.

The line was picked from 20 brainstormed candidates against the judge brief
(see the candidates file): it is first a real auto-reply a person would
actually set (away status + return day + urgent channel), then warm, then a
small dry laugh — "Email is on holiday with me" — in a voice of its own, and
short enough (77 chars) to read at one glance on a phone screen.
"""

import os
import sys

# The chosen line (77 characters, UTF-8, one line, no trailing newline in
# the entry itself — the gate counts characters, so the file holds exactly
# these characters and nothing else).
LINE = "I'm away until Monday \u2014 if it's urgent, text me. Email is on holiday with me."


def output_path() -> str:
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR, else /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str) -> None:
    """Write the line, creating the output directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


def verify_entry(path: str) -> bool:
    """Read the file back; it must match the chosen line exactly and pass
    the judge's gate (1-120 chars, not only whitespace, single line)."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if text != LINE:
        return False
    try:
        check_gate(text)
    except ValueError:
        return False
    return True


def check_gate(line: str) -> None:
    """Fail fast if the line ever drifts outside the judge's gate."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > 120:
        raise ValueError(f"entry line is {len(line)} chars, gate allows 1-120")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main(argv: list[str]) -> int:
    check_gate(LINE)
    path = output_path()
    write_entry(path)
    if not verify_entry(path):
        print(f"ERROR: {path} does not match the chosen line", file=sys.stderr)
        return 1
    if "--validate" in argv:
        print(f"OK: {len(LINE)} chars, entry.txt matches exactly")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

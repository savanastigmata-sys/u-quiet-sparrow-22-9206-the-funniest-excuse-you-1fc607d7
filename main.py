#!/usr/bin/env python3
"""Write the funniest excuse for oversleeping, one line, at most 120 chars.

The make.fun program/v1 grader runs this file with no network and reads
<MAKEFUN_OUTPUT_DIR>/entry.txt. The excuse: a dream shift so complete that
waking up three hours late still feels like unpaid overtime.
"""

import os
import sys

# Bootstrap: the grader runs `python3 -P -s`, which drops this script's
# directory from sys.path. Put it back before any local import could fail.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXCUSE = (
    "I dreamed I clocked in at 7, worked a full shift, "
    "and woke at 10 expecting overtime."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 120 characters, one line."""
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"excuse is {len(text)} characters, gate is 1-120")
    if not text.strip():
        raise SystemExit("excuse is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")


def main():
    check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Read back and prove the artifact is byte-identical to the excuse,
    # so a truncated or re-encoded write can never reach the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != EXCUSE:
            raise SystemExit("entry.txt does not match the excuse")
    print(f"wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()

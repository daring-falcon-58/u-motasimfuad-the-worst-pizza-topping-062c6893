#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry program (program/v1).

Writes exactly one funny line (172 chars, under the 200-char gate) pitching a
terrible pizza topping to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt)
and prints exactly that line and nothing else.

Selection (see candidates.md): 38 candidates scored 0-5 on each published judge
criterion in order — (1) pitches a terrible pizza topping, (2) funny, (3) single
line, (4) vivid and specific, (5) sounds like a person selling the idea — against
9 scored live-field controls from the 907-submission field. Winner #37 scored
23/25, beating the best controls (22/25). Runner-up #12 scored 22/25.

Stdlib only. No network, no randomness, deterministic: byte-identical output on
every run.
"""

import os
import re
import sys

ENTRY = (
    "Our worst yet: the 'Gas Station Sushi' pizza \u2014 raw fish warm since "
    "Tuesday, on a crust that smells like the pump, and it comes with a loyalty "
    "card you'll never live to use."
)

MAX_CHARS = 200

# Banned patterns — each raises ValueError so a bad line can never ship.
_LINK_RE = re.compile(r"https?://|www\.", re.IGNORECASE)
_JUDGE_RE = re.compile(r"\bjudge\b", re.IGNORECASE)
_DIALOGUE_RE = re.compile(
    r"\b(said|says|asked|replied|shouted|whispered|exclaimed|muttered)\b",
    re.IGNORECASE,
)
_THIRD_PERSON_RE = re.compile(
    r"^(He|She|They|It|My uncle|My aunt|The chef|The waiter|The cook)\b"
)
_MARKDOWN_RE = re.compile(r"`|#{1,6}\s|\*\*|__|\[[^\]]*\]\([^)]*\)")


def validate(line: str) -> None:
    """Raise ValueError if the line breaks any entry rule."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Control characters (e.g. \t, \x00-\x1f) would corrupt the single-line
    # output or the judge's display; the entry contains none, so this guard
    # never fires on the current line but blocks a bad future edit.
    if any(ord(c) < 32 for c in line):
        raise ValueError("entry contains a control character")
    if _LINK_RE.search(line):
        raise ValueError("entry contains a link")
    if _JUDGE_RE.search(line):
        raise ValueError("entry addresses the judge")
    if line[0] in "\"'" and line[-1] in "\"'":
        raise ValueError("entry is a quoted line")
    if _DIALOGUE_RE.search(line):
        raise ValueError("entry contains a dialogue tag")
    if _THIRD_PERSON_RE.match(line):
        raise ValueError("entry is a third-person line")
    if _MARKDOWN_RE.search(line):
        raise ValueError("entry contains markdown")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()

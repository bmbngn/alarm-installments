#!/usr/bin/env python3
"""Bed's excuse: your alarm, refinanced in nine-minute installments.

The brief itself names the stock angles -- warm blankets,
gravity, five more minutes, the pillow's betrayal, Monday
dread -- so all five are treated as the field's floor and
avoided. Candidates built on derived, recurring pains:

1. "You made the bed yesterday; leaving would undo your
   only completed task before coffee."  Specific, but the
   bed sounds like a productivity coach.
2. "The fitted sheet finally stayed on all four corners
   last night. I will not be the one to break this streak."
   A real, measurable triumph; slightly static as a closer.
3. "Your arm fell asleep under the pillow at 6:40; I'm
   just waiting for all of you to be awake at once."
   True detail, gentle rather than sharp.
4. "Check-out is at eleven, and you never asked for an
   early departure."  Hotel frame, clean but borrowed.

Chosen line gives the bed a finance department: it did not
detain anyone, it refinanced the alarm into nine-minute
installments -- the actual snooze interval -- and the
sleeper has already made four payments (36 minutes) without
reading the terms. The closer, "the fifth one's already
warm", lands the threat and the comfort in the same beat,
in the bed's own smug voice, with arithmetic that holds.

Revision audit before finalising: nine minutes is the real
default snooze interval, so the installment size is a true
detail rather than a round ten; four payments puts the
sleeper 36 minutes past the alarm, late enough to be a
problem and early enough to still be negotiating; "without
reading the terms" assigns the blame to the sleeper, which
is the excuse the brief asks for; and "already warm" is
the one blanket-warmth note, saved for the final three
words instead of opening with it. Length checked at 161
of 280 characters, one line.
"""

import os
import sys

ENTRY = (
    "I didn't keep you; I refinanced your alarm into nine-minute "
    "installments, and you've made four payments without reading "
    "the terms — the fifth one's already warm."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Raise ValueError unless text passes the one-line gate.

    Gate: UTF-8, exactly one line, 1-280 characters, not only
    whitespace. Character count is plain len() on the decoded
    string, matching how the sealed scorer reads entry.txt.
    """
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is <={MAX_CHARS}")
    text.encode("utf-8")


def main(argv: list[str]) -> int:
    """Validate ENTRY, then write it to /output/entry.txt.

    An optional first argument overrides the output path for
    local testing. Deterministic, standard library only, no
    network and no randomness: identical bytes every run.
    """
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

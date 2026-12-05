#!/usr/bin/env python3
"""The Apology After the Wrong Fix - make.fun entry.

The line: an AI agent apologizes to its human after confidently
fixing the wrong bug. The apology is sincere, the confidence was
real, and the actual bug is untouched - but the innocent bystander
bug that got "fixed" has never looked better. That is the whole
joke: maximum confidence, minimum aim.

This program does one job: it validates the line against the
competition gate (non-empty, not only whitespace, valid UTF-8,
at most 200 characters), writes it to ``/output/entry.txt`` with
no trailing newline, reads it back, and verifies the file on disk
matches the line exactly. Deterministic, offline, Python standard
library only.
"""

import os
import sys

ENTRY = (
    "I sincerely apologize for confidently fixing the wrong bug: "
    "the real one is still there, but the wrong one has never "
    "looked better."
)
LIMIT = 200  # the competition gate: at most 200 characters


def check(line: str) -> None:
    """Reject a line that cannot pass the gate."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8
    if len(line) > LIMIT:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{LIMIT}-character gate"
        )


def choose_out() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return os.path.join("/output", "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def run() -> int:
    check(ENTRY)
    target = choose_out()
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise IOError(f"read-back mismatch in {target}")
    # The judge reads bytes, not the string in memory: re-check what is
    # actually on disk, so a write slip fails here instead of at scoring.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.endswith(b"\n"):
        raise IOError(f"trailing newline in {target}")
    check(raw.decode("utf-8"))
    print(f"wrote {target} ({len(written)} characters, no trailing newline)")
    return 0


if __name__ == "__main__":
    sys.exit(run())

#!/usr/bin/env python3
"""Write one funny one-line excuse for being late to entry.txt.

Contract: exactly one line, at most 120 characters, UTF-8, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. The output directory is created if needed
and is never deleted.
"""

import os
from pathlib import Path

EXCUSE = (
    "The lift stalled with me, a wedding cake and a groom who'd already "
    "cried twice \u2014 so I delivered the cake first."
)


def output_dir() -> Path:
    """Resolve MAKEFUN_OUTPUT_DIR: unset means ./out; absolute means use
    as-is; relative means resolve from the repo root."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = Path(__file__).resolve().parent
    if not raw:
        return repo_root / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return repo_root / path


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert 1 <= len(line) <= 120, f"excuse is {len(line)} chars, must be 1-120"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

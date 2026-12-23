#!/usr/bin/env python3
"""Elevator excuse entry for make.fun.

One line, first person, from the elevator that stopped between floors:
the gap between floors is reframed as the only break room where nobody
presses its buttons -- literal buttons, and the other kind.

The program writes that single line to ``entry.txt`` under
``$MAKEFUN_OUTPUT_DIR`` (default ``/output``), after a guard check that
keeps the line single, unpadded, and within the 160-character cap.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm not stuck; between floors is the only break room "
    "where nobody presses my buttons."
)
MAX_CHARS = 160


def check(text: str) -> None:
    """Guard the contest shape: one line, no padding, within the cap."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry has doubled spaces or tabs")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")


def destination() -> Path:
    """Resolve the output path from the harness environment."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def emit(text: str, path: Path) -> None:
    """Write atomically: temp file in place, then rename over."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(path)


def main() -> int:
    check(ENTRY)
    path = destination()
    emit(ENTRY, path)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars -> {path}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

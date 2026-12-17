#!/usr/bin/env python3
"""Write the self-incriminating bug-report subject line to entry.txt.

The joke: the reporter is complaining that the photos app keeps
resurfacing his ex, but the evidence convicts him in the last three
words -- he personally filled an album called "Never Again" with
400 pictures. The named album and the specific count make the
blunder concrete and unmistakable to any reader, no tech knowledge
needed, and the turn lands at the very end of the line.
"""

import os
from pathlib import Path

LINE = (
    "Photos app keeps resurfacing my ex from the 'Never Again' "
    "album I filled with 400 pictures"
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    The trailing newline appended on write is not counted.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

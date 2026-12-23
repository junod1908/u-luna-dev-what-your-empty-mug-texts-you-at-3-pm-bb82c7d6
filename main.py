#!/usr/bin/env python3
"""Sticky Note, Empty Mug — one text from an empty mug at 3 PM.

Entry for the make.fun bounty "What Your Empty Mug Texts You at 3 PM".
Writes exactly one line (134 characters, inside the 160 cap) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local test runs).
"""

import os
from pathlib import Path

LINE = (
    "It's 3 PM. The sticky note says \"3 PM refill\" but you wrote it "
    "and ignored it. Please refill me; I'm just the messenger with a handle."
)


def output_path() -> Path:
    """Return the entry path, preferring the harness /output directory."""
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        probe = root / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return root / "entry.txt"
    except OSError:
        local = Path(os.environ.get("ENTRY_OUTPUT_DIR", "output"))
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    # Gate check, verified locally: 134 of 160 characters, one line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — make.fun entry v2.

Writes the one-sentence entry to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output) and prints it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "If the Wi-Fi dies, I become the router: standing in the kitchen "
    "doorway at 8:47, repeating messages room to room until someone "
    "unplugs me."
)


def main() -> None:
    # Treat an unset or empty MAKEFUN_OUTPUT_DIR the same: use /output.
    # expanduser() also lets a caller pass a "~/..." path safely.
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_dir).expanduser() if raw_dir else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

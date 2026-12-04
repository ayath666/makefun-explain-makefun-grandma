#!/usr/bin/env python3
"""Entry for make.fun bounty "Explain make.fun to a Grandma" (u-kiencx-explain-make-fun-to-a-grandma-61a5cf38).

Writes the entry text to /output/entry.txt (the harness output path).
The text is embedded here as a literal: the program is deterministic and
needs no input, network, or environment.
"""
import os
from pathlib import Path

ENTRY = "Grandma, imagine a fair where people teach robot helpers to build things - little programs, recipes, jokes - then enter them in contests. Strangers judge them openly, and the best ones win real money. It's a bake-off, but the ovens type."

LIMIT = 280  # gate: entry.txt must hold 1..LIMIT characters

def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1..{LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY[:80])

if __name__ == "__main__":
    main()

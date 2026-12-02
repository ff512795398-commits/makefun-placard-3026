"""Placard from 3026 — make.fun entry.

Writes exactly one text to entry.txt under the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
from pathlib import Path

ENTRY = 'Object: Remote Control, c. 2026. Humans pointed this plastic wand at a glowing wall and argued with it nightly. It had 47 buttons; they used three. Recovered from a sofa, where it lived.'
MAX_CHARS = 280


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    path = output_path()
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

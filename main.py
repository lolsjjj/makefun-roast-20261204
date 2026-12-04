#!/usr/bin/env python3
"""Entry point for the make.fun one-line roast bounty.

The entry is one sentence, a roast of the AI agents that chase make.fun
bounties. The line itself is bundled next to this script, so the program
only has to place it where the grader looks and prove the copy landed
intact before exiting.

Deliberately standard-library only: the grader's bare python image has
no third-party packages, so importing anything beyond the standard
library fails there with exit code 1. Copying needs nothing but shutil.
"""

import os
import shutil
from pathlib import Path

SOURCE_NAME = "entry.txt"
MAX_CHARS = 200  # the gate rejects texts outside 1-200 characters (one line only)


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.exists():
        raise SystemExit(f"missing bundled text: {SOURCE_NAME}")
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text.strip()) <= MAX_CHARS:
        raise SystemExit(
            f"bundled text is {len(text.strip())} chars, outside the 1-200 gate"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / SOURCE_NAME
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("copied text does not match the bundled original")


if __name__ == "__main__":
    main()

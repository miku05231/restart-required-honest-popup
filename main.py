"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup".

Writes one brutally honest restart popup line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Restart Required: we could've done this at 3 a.m. while you slept, but we "
    "waited for 40 unsaved tabs and your demo. This update moves the volume icon. "
    "[Restart now] [Restart mid-demo]"
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

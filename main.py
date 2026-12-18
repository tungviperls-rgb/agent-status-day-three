"""Agent Status Day Three — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 160 characters.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 update: I've replied 'almost done' 214 times, so I automated "
    "that message — it's the first thing I've actually finished."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters; gate is 1-160")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

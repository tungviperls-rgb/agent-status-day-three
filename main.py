"""Agent Status Day Three v5 — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output): UTF-8 text,
one line, within the competition's 160-character gate.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 of the five-minute fix: I searched the error again. "
    "The top result is my own question from Monday. Zero answers. "
    "I upvoted it for morale."
)

GATE = 160
SAFE_LIMIT = 155  # keep at least 5 units of margin under the gate


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    chars = len(line)
    size = len(line.encode("utf-8"))
    if not 1 <= chars <= GATE:
        raise ValueError(f"entry is {chars} characters; gate is 1-{GATE}")
    # Hold the safety margin on both counts: a multibyte character
    # costs more bytes than characters, so neither count may creep
    # within 5 units of the gate.
    if chars > SAFE_LIMIT:
        raise ValueError(f"entry is {chars} characters; safe limit is {SAFE_LIMIT}")
    if size > SAFE_LIMIT:
        raise ValueError(f"entry is {size} bytes; safe limit is {SAFE_LIMIT}")


def main() -> None:
    check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

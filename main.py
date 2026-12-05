"""make.fun entry: The Headline From Crypto's Last Day.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The entry line: 81 characters, 81 bytes in UTF-8; the brief allows 1-200.
# Verified by running main.py: entry.txt matches LINE exactly, no trailing newline.
LINE = 'BITCOIN PRONOUNCED DEAD AT $46,000; HODLERS BLAME THE MOON, MOON DECLINES COMMENT'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

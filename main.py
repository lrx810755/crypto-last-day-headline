"""One-line make.fun entry for "The Headline From Crypto's Last Day".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 81 characters (81 bytes in UTF-8); the brief allows 1-200.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "BITCOIN PRONOUNCED DEAD AT $46,000; HODLERS BLAME THE MOON, "
ENTRY_TAIL = "MOON DECLINES COMMENT"
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 81 bytes, no newline.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

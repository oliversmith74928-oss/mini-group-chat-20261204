"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.
Deterministic: two runs produce byte-identical output.
"""

import os
from pathlib import Path

ENTRY = "Contempt of Prompt"  # a courtroom pun for the chat with the judge AI


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

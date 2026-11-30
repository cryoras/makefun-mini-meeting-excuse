"""Write the picked excuse: the invite made me the agenda item, so I won't spoil the reveal."""

import os
from pathlib import Path


ENTRY = "Sorry, I can't make the meeting; the invite lists me as the agenda item, and I don't want to spoil the reveal."
LINE_BREAKS = "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must contain between 1 and 140 characters")
    if not ENTRY or ENTRY.isspace():
        raise ValueError("entry must not be blank")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(char in ENTRY for char in LINE_BREAKS):
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

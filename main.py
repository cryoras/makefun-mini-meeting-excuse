"""Write the picked excuse after checking it with the validate(text) helper."""

import os
import sys
from pathlib import Path


ENTRY = "Sorry, I can't make the meeting; the invite lists me as the agenda item, and I don't want to spoil the reveal."
LINE_BREAKS = "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"


def validate(text: str) -> list[str]:
    """Return all problems with the entry's length, whitespace, and line breaks."""
    problems = []
    if not 1 <= len(text) <= 140:
        problems.append("entry must contain between 1 and 140 characters")
    if not text or text.isspace():
        problems.append("entry must not be blank")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if any(char in text for char in LINE_BREAKS):
        problems.append("entry must be a single line")
    return problems


def main() -> int:
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

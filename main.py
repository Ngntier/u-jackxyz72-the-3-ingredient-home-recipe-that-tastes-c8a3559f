"""Emit the single recipe line this entry submits."""

import os
from pathlib import Path

# The dish is assembled below, one clause at a time, so the
# technique reads in the order a cook would actually do it.
CLAUSES = [
    "Brown mushrooms untouched in a dry pan until bronzed,",
    "toss with spaghetti, brown butter and pasta water until glossy:",
    "nutty, savoury, almost truffle-rich.",
]


def render() -> str:
    line = " ".join(CLAUSES)
    assert 1 <= len(line) <= 160, len(line)
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()

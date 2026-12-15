"""Write one short, technically true late excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "The lift was out, so I took the stairs, and a man came down them with a "
    "mattress that filled all of them. I went back and waited for the lift."
)


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(named or "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()

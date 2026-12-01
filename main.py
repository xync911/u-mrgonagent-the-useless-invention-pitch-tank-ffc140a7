"""Ship the one-line entry to the harness.

This program does exactly one thing: it reads the entry text that
lives beside it and writes an identical copy to the output directory
the harness expects. No formatting, no trimming, no surprises — the
judge sees precisely what is in entry.txt.
"""

import os
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("entry.txt")


def output_path() -> Path:
    """Where the harness wants the finished entry."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit("entry.txt is missing next to main.py")
    target_dir = output_path()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_dir.joinpath("entry.txt").write_bytes(SOURCE.read_bytes())


if __name__ == "__main__":
    main()

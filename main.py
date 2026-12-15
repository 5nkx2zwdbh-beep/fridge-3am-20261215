#!/usr/bin/env python3
"""The fridge texts at 3AM, rewritten by hand."""
import os
from pathlib import Path

TEXT = (
    "It is 3am. The leftover noodles have formed a union, and "
    "they are asking why you keep opening me just to look at them."
)


def main():
    assert TEXT.startswith("It is 3am.")
    assert "noodles have formed a union" in TEXT
    assert "\n" not in TEXT and len(TEXT) < 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

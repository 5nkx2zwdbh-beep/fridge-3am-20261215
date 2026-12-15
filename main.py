#!/usr/bin/env python3
"""The fridge texts at 3AM."""
import os
from pathlib import Path

fridge_text = 'It is 3am. The leftover noodles have formed a union, and they are asking why you keep opening me just to look at them.'
assert '3am' in fridge_text, 'fridge at 3am'
assert 'noodles' in fridge_text, 'kitchen after midnight'
assert len(fridge_text) < 200, 'one short line'
assert "\n" not in fridge_text, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(fridge_text + "\n", encoding="utf-8")
print(fridge_text)
# Revised: fridge voice stays dry and needy.

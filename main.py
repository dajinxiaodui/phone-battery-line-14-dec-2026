#!/usr/bin/env python3
"""Write one line in the voice of a phone battery at 3%.

The verdict rests on one specific, self-inflicted detail: the owner
studied battery saving at length while ignoring the charger beside
them, so the closing two words can stay deadpan.
"""

import os
from pathlib import Path

# Final line: "40-minute" measures the waste, "twice" doubles it, and
# the unplugged charger beside them makes it a choice, not bad luck.
LINE = (
    "3% left. You watched a 40-minute battery-saving video twice, "
    "full brightness, beside an unplugged charger. Education works."
)

MAX_CHARS = 200  # sealed gate: /output/entry.txt must be 1-200 characters
MAX_WORDS = 25  # task rule: one line of 25 words or fewer


def main() -> None:
    # Fail loudly here if an edit ever breaks the gate or word cap.
    char_count = len(LINE)
    word_count = len(LINE.split())
    assert 1 <= char_count < MAX_CHARS, f"char count {char_count} not under {MAX_CHARS}"
    assert word_count <= MAX_WORDS, f"word count {word_count} over {MAX_WORDS}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.startswith("3%"), "battery must speak from its last 3%"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"characters: {char_count}/{MAX_CHARS}")
    print(f"words: {word_count}/{MAX_WORDS}")


if __name__ == "__main__":
    main()

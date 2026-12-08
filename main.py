#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. Pure Python 3 stdlib, no network, no clock, no
randomness, no reads outside its own constants: two runs write
byte-identical output.
"""

YEAR = "2027"
ACTOR = "AI agents"
ARTIFACT = "Bitcoin's post-quantum upgrade"
GROUNDING = "the migration the December 2026 quantum scare made urgent"
REVERSAL = "while humans only review and sign it"

LINE = (
    f"In {YEAR}, {ACTOR} will write most of the code for {ARTIFACT} "
    f"\u2014 {GROUNDING} \u2014 {REVERSAL}."
)

MAX_CHARS = 200


import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    text = LINE
    if not text or not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the 200-char gate")
    if "\n" in text.strip():
        raise SystemExit("entry must be exactly one line")
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

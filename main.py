#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (max 180 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the single best real-world upgrade for a packet of instant noodles.
Verified: 179 chars, one sentence, UTF-8.
"""

import os

MAX_CHARS = 180  # competition gate: entry must be 1-180 characters

LINE = (
    "A pinch of baking soda in the noodle water makes limp packet noodles "
    "springy and golden, snapping like fresh ramen, and the bowl suddenly "
    "has a backbone, for the price of nothing."
)


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.count(".") == 1, "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

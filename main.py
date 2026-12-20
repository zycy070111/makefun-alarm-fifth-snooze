#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Craft note: after five snoozes the alarm clock should sound less like a
reminder and more like a tired witness. The blanket winning and the cold
floor staying undefeated grounds the joke in the physical standoff in
bed, and personifying last night's "early start" promise as filing for
divorce turns a broken resolution into the punchline.
"""

import os

LINE = (
    "Fifth snooze: your blanket is winning, the cold floor is "
    "undefeated, and last night's 'early start' just filed for divorce."
)

assert len(LINE) < 140
assert LINE.endswith(".")
assert LINE.count(".") == 1
assert "!" not in LINE and "?" not in LINE and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

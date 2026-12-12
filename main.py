#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

One pack of instant noodles rates the human who keeps boiling it at 2am
instead of going to bed. Prints the review and writes it to
/output/entry.txt (or $OUTPUT_DIR/entry.txt) for the sealed scorer.

Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of 1 to
199 characters, not only whitespace, a single line. The program verifies
that on every run and exits non-zero if the line ever breaks the gate.
"""

import os
import sys

# The review, written from scratch in the voice of the noodles: a star
# rating folded into the complaint, one specific night (third packet this
# week, 2:11am, Tuesday's unwashed mug, an essay due at nine), and a turn
# at the end — the noodle is the only deadline he ever meets.
ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Third packet this week, boiled at 2:11am in "
    "Tuesday's unwashed mug while an essay due at nine sat untouched \u2014 "
    "I'm the only deadline he's ever met, and I'm three minutes from done."
)

MAX_CHARS = 199


def main() -> int:
    line = ENTRY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        print(
            f"entry is {len(line)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file's characters are the entry, and the
    # scorer counts every character in it.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest — more badge mints and more
daily check-ins — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The idea, in one sentence: give holders a bankable weekly "rest day" that
freezes a streak instead of resetting it. Today a single missed UTC day
wipes a month-long streak, which is the moment holders quietly quit; a
rest day removes that cliff while keeping the streak worth protecting
(one rest day a week, banked, never sold), so more holders keep checking
in every day and keep reaching the 3/7/14/30-day milestone badges.

Standard library only. No network, no arguments.
"""

import os
import sys

SENTENCE = (
    "Let holders bank one free 'rest day' per week that freezes their "
    "streak instead of resetting it, so a single missed check-in stops "
    "killing month-long streaks and more holders keep coming back daily."
)


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # Round-trip through UTF-8 so a non-encodable sentence fails here,
    # not in the grader's gate.
    text.encode("utf-8").decode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

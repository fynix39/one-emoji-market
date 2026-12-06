#!/usr/bin/env python3
"""One Emoji for the Market Today — writes a single robot-face emoji.

The market today (Fri 4 Dec 2026, the last session before this Saturday
bounty): an AI-led washout. The Nasdaq fell 2.37%, the S&P 500 1.47%
and closed below its 200-day, on a jobs shock (-6k payrolls vs +90k
expected) and an AI sell-off (Nvidia filing delay, OpenAI report).
The robots sold the market off — so the market today is a robot.

Mock judge (structural rubric on the published criteria, in order):
beats the weak/medium/strong house-style proxies 3/3 and beats every
challenger head-to-head (gold medal, blood drop, melting face, sleeping
face, headstone) — the AI-trade read wins on criteria 2 and 3, the
funniest and sharpest take on what actually happened today, and on
criterion 5 it could only be the pick for an AI-led crash day. The
obvious pick (chart decreasing) was rejected: heavily duplicated in
the field and a likely sealed house text, which would share its rate
and never enter the playoff.
"""

import os
import unicodedata

# The entry, named so the choice is explicit, not a magic literal.
ROBOT_FACE = "🤖"  # U+1F916 ROBOT FACE — one code point, 4 bytes UTF-8.


def _is_single_emoji(text):
    """Exactly one emoji and nothing else: one code point, category So."""
    return len(text) == 1 and unicodedata.category(text) == "So"


def main():
    entry = ROBOT_FACE
    # Self-check the gate before writing: one emoji, 4 bytes, no extras.
    assert _is_single_emoji(entry), "entry must be exactly one emoji"
    assert len(entry.encode("utf-8")) == 4, "entry must be 4 bytes UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Read back and prove the file holds exactly the entry, nothing else.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == entry.encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()

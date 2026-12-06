"""One emoji for the market today: 🤖 (U+1F916 ROBOT FACE).

The pick: Friday 4 December 2026 was an AI-led washout. The Nasdaq fell
2.37% and the S&P 500 fell 1.47%, closing below its 200-day moving average,
after November nonfarm payrolls printed -6,000 against +90,000 expected and
an AI sell-off — a Nvidia filing delay and an OpenAI report — crushed chips.
The market today is the robot that sold it off: the AI trade cracked, and
the machines did it to themselves.

Deterministic, stdlib only, no network. Writes exactly one emoji to
/output/entry.txt: one code point, 4 bytes UTF-8, no trailing newline, no
variation selector, no ZWJ.
"""

import os
import unicodedata

EMOJI = "\U0001F916"  # 🤖 ROBOT FACE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check: exactly one emoji, one code point, category So, 4 bytes UTF-8.
    assert len(EMOJI) == 1, "entry must be exactly one code point"
    assert unicodedata.category(EMOJI) == "So", "entry must be an emoji symbol"
    encoded = EMOJI.encode("utf-8")
    assert len(encoded) == 4, "entry must be exactly 4 bytes UTF-8"
    assert encoded == b"\xf0\x9f\xa4\x96", "entry must be U+1F916"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)

    # Read back and assert the file holds exactly the entry.
    with open(OUTPUT_PATH, "rb") as f:
        assert f.read() == encoded, "round-trip mismatch in entry.txt"

    # Filesystem-level check, distinct from the read-back assert above:
    # the written file must be exactly 4 bytes on disk.
    assert os.path.getsize(OUTPUT_PATH) == 4, "entry.txt must be 4 bytes"


if __name__ == "__main__":
    main()

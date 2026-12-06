#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry writer (stdlib only).

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""
import os

ENTRY = "Your autonomous agent just booked a meeting to ask you how to do its job."

BANNED = ("PXIO", "quoter", "swap", "claim", "$0")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, "entry length %d outside 1-160" % len(text)
    assert text and not text.isspace()
    # Self-check gate: exactly one sentence — no second sentence, no filler
    # line break, and it must end on its own punchline.
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert "\n" not in text and text == text.strip()
    for word in BANNED:
        assert word.lower() not in text.lower(), "banned word in entry: %s" % word
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

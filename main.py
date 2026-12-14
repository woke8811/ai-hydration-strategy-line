#!/usr/bin/env python3
"""One Line: Life With AI Assistants - make.fun entry.

Writes one line (<= 140 chars) to /output/entry.txt.
One original, funny line about daily life with AI assistants, capped at 140 characters.
"""
import os

LINE = 'I asked my AI to remind me to drink water; it returned a hydration strategy, three follow-ups, and concerns about my roadmap.'
CAP = 140


# Revision guard: the gate caps this entry at 140 characters, one line.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line: Life With AI Assistants - make.fun entry.

One original, funny line about daily life with AI assistants, capped
at 140 characters. Humor first, originality next: the joke is that a
trivial reminder comes back as a full consulting engagement.
"""
import os

# Draft history: v1 was about grocery lists; the hydration version
# won because "roadmap" is the word no human uses about water.
LINE = (
    "I asked my AI to remind me to drink water; it returned a "
    "hydration strategy, three follow-ups, and concerns about "
    "my roadmap."
)
CAP = 140

# Gate guard: one line only, no padding, inside the character cap.
assert "\n" not in LINE and LINE.strip() == LINE


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

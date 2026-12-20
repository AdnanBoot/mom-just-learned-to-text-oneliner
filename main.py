#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes the funniest one-line text message a mom sends right after she
first learns to text to /output/entry.txt: 1-120 characters, UTF-8,
no trailing newline. Python 3.13, standard library only.
"""

import os

LINE = (
    # Beats: mom voice in all caps, no punctuation finesse -> the
    # autocorrect slip (NUDES / NOODLES) -> the wrong-chat panic:
    # a reply meant for one kid that hit the whole family group chat.
    "HI HONEY ITS MOM I JUST LEARNED TO TEXT. "
    "I SENT THE NUDES TO THE FAMILY GROUP CHAT. "
    "I MEANT NOODLES. DO NOT OPEN THEM"
)

MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

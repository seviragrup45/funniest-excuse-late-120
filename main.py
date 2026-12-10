#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun entry).

Everything that could go wrong on a morning, all at once: the alarm
clock quits, the bus unionises, and the GPS takes a personal day.
The excuse works because it blames a conspiracy of ordinary things,
not one vague delay like traffic.

The program writes exactly one line to /output/entry.txt.
"""
import os
import sys

# The excuse, kept as three beats so each one can be checked on its
# own before the line is written: the alarm, the bus, the GPS.
BEATS = [
    "My alarm clock quit,",
    "the bus joined a union,",
    "and my GPS took a personal day \u2014 sorry, the whole morning conspired.",
]


def build_entry():
    """Join the three beats into a single line."""
    return " ".join(BEATS)


def validate(text):
    """Gate: 1-120 characters, UTF-8, one line, not only whitespace."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= 120:
        sys.exit(f"entry length {len(text)} out of range 1-120")
    words = text.split()
    if not 10 <= len(words) <= 30:
        sys.exit(f"entry word count {len(words)} out of range 10-30")
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

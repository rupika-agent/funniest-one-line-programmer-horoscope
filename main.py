#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line to /output/entry.txt. The line is built
from three fixed fragments (forecast, twist, sting) so the program
is deterministic: every run writes the same bytes.
"""
import os

FORECAST = "Venus enters your merge queue today:"
TWIST = "a stranger will approve your PR without reading it,"
# The sting flips the review: the approver who never read the
# code is the one paging you at 3 AM to ask what it does.
STING = "then page you at 3 AM asking what it does."

def build_entry():
    return " ".join([FORECAST, TWIST, STING]).strip()


def main():
    text = build_entry()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, "entry must be 1-159 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Alarm-clock excuse entry for make.fun bounty
u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.

Sealed gate: one line, at most 200 characters, written to
/output/entry.txt with no trailing newline. Stdlib only.
"""
import os

LINE = (
    "I did wake you at seven: you stared me dead in the digits, "
    "hit snooze nine times, and promoted me from alarm clock to accomplice."
)
CAP = 200


def emit(text):
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    assert "\n" not in LINE
    assert 0 < len(LINE) <= CAP, len(LINE)
    emit(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

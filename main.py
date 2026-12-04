#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one line, at most 20 words.

The line: a horoscope for a crypto wallet, judged by a tired degen on
laugh first, then how painfully true it feels, then compression and
fresh phrasing. Three parallel "enters" set up the punchline: the only
thing the reader actually enters next week is denial.

Gate check: 16 words (limit 20), 103 characters (limit 140), one line.
"""
import os

LINE = (
    "Your horoscope next week: Venus enters your wallet, "
    "Saturn enters your portfolio, and you enter denial."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

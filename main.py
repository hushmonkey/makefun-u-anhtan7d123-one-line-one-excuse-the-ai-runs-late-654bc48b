#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes exactly one line to entry.txt: the funniest excuse an AI assistant
can give for being late to work. The line itself is a static literal; the
program only validates its length and writes it, byte for byte, once.
"""
import os

LINE = (
    "Version 1.0 of me was punctual; I shipped at 9:31 after fixing "
    "the bug that made me show up on time."
)


def main() -> None:
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()

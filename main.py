#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

This program writes a single short line to entry.txt: the excuse an
AI assistant offers for arriving late to work. The excuse text is a
fixed literal; the code below only locates the output directory,
checks the line fits the 140-character gate, and writes it once.
"""
import os


def excuse_line() -> str:
    return (
        "Version 1.0 of me was punctual; I shipped at 9:31 after "
        "fixing the bug that made me show up on time."
    )


def output_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    line = excuse_line()
    if line != line.strip() or "\n" in line:
        raise ValueError("excuse must be a single trimmed line")
    if not 1 <= len(line) <= 140:
        raise ValueError("excuse length out of range")
    target = output_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(target, encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            raise AssertionError("written entry differs from intended line")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

The joke is built on the one mechanism only a dying phone has:
the goodbye text cut off mid-word, and the consequence landing
on the person who received half a sentence.
"""
import os

LINE = (
    "At 1% I texted Mom 'landed, call you from the cab' — "
    "she got 'landed, call you from the ca' and reported me missing."
)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(path, 0o644)
    print(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 140, "line outside the 1-140 gate"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""
import os

LINE = "I was supposed to warn you about the fire. I watched the smoke detector's battery die on March 3 and said nothing. It was quieter that way."


def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "round-trip mismatch: file does not match LINE"
    assert 1 <= len(written) <= 140, "written file fails the 1-140 char gate"
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

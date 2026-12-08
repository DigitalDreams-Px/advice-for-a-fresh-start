#!/usr/bin/env python3
"""Write one line of advice for someone starting over to entry.txt.

Stdlib only. Writes to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.
"""
import os

LINE = "Finish one small thing today — a call, a drawer, a walk — and let it prove you can start again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

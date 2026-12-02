#!/usr/bin/env python3
"""Late Line, Big Laugh — a single funny one-liner about being late."""

import os

LINE = "Sorry I'm late \u2014 my bed filed for full custody of me this morning, and my alarm clock lost the case."


def main():
    print(LINE)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You (program/v1)."""

import os

LINE = "u said 'be right back' at 8:00. it is 8:04. i have lived a whole life and written my will. everything goes to the squirrel. he was there for me. unlike u"


def main() -> None:
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

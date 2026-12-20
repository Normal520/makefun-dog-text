#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You (program/v1).

The joke runs on dog time: four minutes of owner absence
stretches, from the dog's side of the door, into an entire
lifetime of waiting, grieving, and putting affairs in order.
So the will is already written, and the estate is simple:
every toy, every buried treasure, goes to the squirrel,
the one witness who stayed in view the whole four minutes.
The final two words are the betrayal charge, delivered flat,
the way a dog would type it with paws and no capital letters.
"""

import os

LINE = "u said 'be right back' at 8:00. it is 8:04. i have lived a whole life and written my will. everything goes to the squirrel. he was there for me. unlike u"


def main() -> None:
    # Prefer the harness output directory when it exists;
    # otherwise fall back to a local output folder for testing.
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    # One line, one trailing newline: the text message itself,
    # exactly as the dog would have sent it at 8:04 sharp.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
